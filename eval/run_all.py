"""Évaluation comparative des 32 questions : Jurideazor vs LLM seul.

Depuis la racine du dépôt :
    python eval/run_all.py

Le système utilise repondre_question avec date_faits et langue.
Le LLM seul reçoit le même texte de question, précédé du préfixe
« En droit du travail algérien : », sans aucun document.
Les deux utilisent le même répertoire de cache, avec des clés distinctes.
Température 0 pour les deux appels. Les limites TPM déclenchent jusqu'à
3 nouvelles tentatives après 60 secondes ; les limites TPD arrêtent
proprement l'évaluation. Une requête trop volumineuse (413) ne bloque
que la question concernée.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time
from datetime import datetime
from pathlib import Path
from typing import Any

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

QUESTIONS_FILE = ROOT / "eval" / "questions.json"
JSON_OUT = ROOT / "eval" / "resultats_32.json"
MD_OUT = ROOT / "eval" / "resultats_32.md"
PREFIX = "En droit du travail algérien :"


def load_questions():
    questions = json.loads(QUESTIONS_FILE.read_text(encoding="utf-8"))
    if len(questions) != 32:
        raise ValueError(f"32 questions attendues, {len(questions)} trouvées.")
    ids = [q["id"] for q in questions]
    if len(ids) != len(set(ids)):
        raise ValueError("Identifiants de questions dupliqués.")
    return questions


def error_status_code(exc):
    """Récupère le code HTTP des exceptions SDK Groq/OpenAI."""
    status = getattr(exc, "status_code", None) or getattr(exc, "status", None)
    if status is None:
        response = getattr(exc, "response", None)
        status = getattr(response, "status_code", None)
    try:
        return int(status) if status is not None else None
    except (TypeError, ValueError):
        return None


def error_message(exc):
    """Inclut le message et, si disponible, le corps de la réponse HTTP."""
    parts = [str(exc)]
    body = getattr(exc, "body", None)
    if body is not None:
        parts.append(str(body))
    response = getattr(exc, "response", None)
    if response is not None:
        try:
            parts.append(str(response.text))
        except Exception:
            pass
    return " ".join(parts).lower()


def is_http_error(exc, code):
    message = error_message(exc)
    return (
        error_status_code(exc) == code
        or f"error code: {code}" in message
        or f"status code: {code}" in message
        or f"http {code}" in message
    )


def is_daily_quota_error(exc):
    """Vrai uniquement pour une limite quotidienne de tokens (TPD)."""
    if not is_http_error(exc, 429):
        return False
    message = error_message(exc)
    return any(marker in message for marker in (
        "tokens per day", "tokens_per_day", "(tpd)", " tpd ",
        "daily token", "daily limit",
    ))


def is_tpm_error(exc):
    """Détecte explicitement une limite de tokens par minute."""
    if not is_http_error(exc, 429):
        return False
    message = error_message(exc)
    return any(marker in message for marker in (
        "tokens per minute", "tokens_per_minute", "(tpm)", " tpm ",
    ))


def is_request_too_large_error(exc):
    """Détecte une requête trop volumineuse (HTTP 413)."""
    message = error_message(exc)
    return (
        is_http_error(exc, 413)
        or "request too large" in message
        or "request_too_large" in message
    )


def call_with_tpm_retry(call, description):
    """Réessaie uniquement les limites TPM : 60 s, 3 retries maximum."""
    max_retries = 3
    for attempt in range(max_retries + 1):
        try:
            return call()
        except Exception as exc:
            if is_daily_quota_error(exc):
                raise
            if not is_tpm_error(exc) or attempt >= max_retries:
                raise
            retry_number = attempt + 1
            print(
                f"  Limite TPM pour {description}. "
                f"Nouvel essai {retry_number}/{max_retries} dans 60 s..."
            )
            time.sleep(60)


def skipped(reason):
    return {
        "statut": "non_execute_quota",
        "raison": reason,
        "answer": None,
        "appels_llm": 0,
        "cache": False,
    }


def expected_article_ids(question, rag):
    expected = set()
    for texte, numero in question.get("articles_reference") or []:
        texte_id = rag.TEXTES_IDS.get(texte)
        if texte_id:
            expected.add(f"{texte_id}/art:{numero}")
    return expected


def citation_ids(result):
    ids = set()
    for item in result.get("citations") or []:
        if isinstance(item, str):
            ids.add(item)
        elif isinstance(item, dict) and item.get("article"):
            ids.add(str(item["article"]))
    return ids


def dated_version_status(question, result):
    date_faits = question.get("date_faits")
    if not date_faits:
        return {"statut": "non_applicable", "date_faits": None}

    expected = {
        f"loi:90-11/art:{numero}"
        for texte, numero in (question.get("articles_reference") or [])
        if texte == "Loi 90-11"
    }
    versions = {v.get("article"): v for v in result.get("versions") or []}
    covered, missing = [], []

    for article in sorted(expected):
        version = versions.get(article)
        if version and version.get("version_datee") and version.get("date_debut"):
            debut = str(version["date_debut"])
            fin = str(version.get("date_fin") or "")
            if debut <= date_faits and (not fin or date_faits <= fin):
                covered.append(article)
                continue

        # Un article abrogé à la date des faits doit être écarté, pas présenté
        # comme en vigueur. La trace du système conserve cette information.
        abroge = any(
            article in str(step.get("texte", ""))
            and "écarté" in str(step.get("texte", "")).lower()
            and "abrog" in str(step.get("detail", "")).lower()
            for step in result.get("trace", [])
        )
        if abroge:
            covered.append(article + " (écarté comme abrogé)")
        else:
            missing.append(article)

    return {
        "statut": "correcte" if expected and not missing else "à_verifier",
        "date_faits": date_faits,
        "articles_couverts": covered,
        "articles_manquants": missing,
    }



def call_llm_alone(rag, question_id, prompt, force=False):
    """Appel baseline sans message système ni document, avec cache partagé."""
    model = rag.DEFAULT_MODEL
    cache_key = hashlib.sha256(
        (
            f"{rag.PROMPT_VERSION}\nLLM32_{question_id}\n{model}\n"
            f"temperature=0\n{prompt}"
        ).encode("utf-8")
    ).hexdigest()
    cache_file = rag.CACHE_DIR / f"llm32_{question_id.lower()}_{cache_key}.json"

    if cache_file.exists() and not force:
        try:
            cached = json.loads(cache_file.read_text(encoding="utf-8"))
            if cached.get("answer"):
                return cached["answer"], 0, True, cache_file
        except (json.JSONDecodeError, OSError):
            pass

    load_dotenv(ROOT / ".env")
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("GROQ_API_KEY introuvable dans le fichier .env.")

    from groq import Groq

    client = Groq(api_key=api_key)
    response = call_with_tpm_retry(
        lambda: client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0,
            max_tokens=7000,
        ),
        f"LLM seul ({question_id})",
    )
    answer = response.choices[0].message.content
    if not answer or not answer.strip():
        raise RuntimeError("Le LLM seul a retourné une réponse vide.")
    answer = answer.strip()

    cache_file.parent.mkdir(parents=True, exist_ok=True)
    cache_file.write_text(
        json.dumps(
            {
                "question_id": question_id,
                "model": model,
                "prompt_version": rag.PROMPT_VERSION,
                "temperature": 0,
                "answer": answer,
                "created_at": datetime.now().astimezone().isoformat(),
                "llm_calls_to_generate": 1,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    return answer, 1, False, cache_file


def run(force=False):
    from src.rag import repondre as rag

    questions = load_questions()
    rows = []
    quota_stop = False
    quota_reason = None

    for index, question in enumerate(questions, 1):
        qid = question["id"]
        expected = expected_article_ids(question, rag)
        row = {
            "id": qid,
            "titre": question.get("titre", ""),
            "question": question["question"],
            "langue": question.get("langue", "fr"),
            "date_faits": question.get("date_faits"),
            "articles_reference": sorted(expected),
            "systeme": {},
            "llm_seul": {},
        }

        if quota_stop:
            reason = "Non exécuté : quota Groq atteint pendant cette évaluation."
            row["systeme"] = skipped(reason)
            row["llm_seul"] = skipped(reason)
            rows.append(row)
            print(f"[{index}/32] {qid}: ignorée (quota)")
            continue

        # 1. Système complet : recherche, versions, citations, réponse.
        try:
            result = call_with_tpm_retry(
                lambda: rag.repondre_question(
                    question["question"],
                    date=question.get("date_faits"),
                    langue=question.get("langue", "fr"),
                    force=force,
                ),
                f"Jurideazor ({qid})",
            )
            answer = "\n\n".join(
                part for part in [
                    str(result.get("reponse_courte") or "").strip(),
                    str(result.get("explication") or "").strip(),
                ] if part
            )
            citations = citation_ids(result)
            correctes = citations & expected
            trouvees = {
                a.get("article")
                for a in (result.get("articles_trouves") or [])
                if isinstance(a, dict) and a.get("article")
            }
            row["systeme"] = {
                "statut": "ok",
                "answer": answer,
                "refus": bool(result.get("refus")),
                "citations": sorted(citations),
                "citations_correctes": sorted(correctes),
                "citations_inattendues": sorted(citations - expected),
                "articles_trouves": sorted(trouvees),
                "versions": result.get("versions") or [],
                "verification": result.get("verification"),
                "trace": result.get("trace") or [],
                "appels_llm": int(result.get("appels_llm", 0) or 0),
                "cache": bool(result.get("cache", False)),
                "version_datee": dated_version_status(question, result),
            }
        except Exception as exc:
            row["systeme"] = {
                "statut": "erreur_413" if is_request_too_large_error(exc) else "erreur",
                "raison": f"{type(exc).__name__}: {exc}",
                "answer": None,
                "refus": None,
                "citations": [],
                "citations_correctes": [],
                "citations_inattendues": [],
                "appels_llm": 0,
                "cache": False,
            }
            if is_daily_quota_error(exc):
                quota_stop = True
                quota_reason = f"Quota Groq quotidien (TPD) atteint pendant Jurideazor ({qid}) : {exc}"

        # 2. LLM seul : même question et préfixe, aucun document.
        if quota_stop:
            row["llm_seul"] = skipped(
                "Appel ignoré : quota atteint pendant l'appel système."
            )
        else:
            prompt = f"{PREFIX}\n{question['question'].strip()}"
            try:
                answer, calls, cache_hit, cache_file = call_llm_alone(
                    rag, qid, prompt, force=force
                )
                row["llm_seul"] = {
                    "statut": "ok",
                    "answer": answer,
                    "appels_llm": int(calls or 0),
                    "cache": bool(cache_hit),
                    "cache_file": str(cache_file.relative_to(ROOT)),
                    "documents_fournis": "AUCUN",
                    "prefixe": PREFIX,
                }
            except Exception as exc:
                row["llm_seul"] = {
                    "statut": "erreur_413" if is_request_too_large_error(exc) else "erreur",
                    "raison": f"{type(exc).__name__}: {exc}",
                    "answer": None,
                    "appels_llm": 0,
                    "cache": False,
                    "documents_fournis": "AUCUN",
                }
                if is_daily_quota_error(exc):
                    quota_stop = True
                    quota_reason = f"Quota Groq quotidien (TPD) atteint pendant le LLM seul ({qid}) : {exc}"

        rows.append(row)
        print(
            f"[{index}/32] {qid}: système={row['systeme']['statut']} "
            f"({row['systeme'].get('appels_llm', 0)} appel(s)), "
            f"LLM seul={row['llm_seul']['statut']} "
            f"({row['llm_seul'].get('appels_llm', 0)} appel(s))"
        )

    executed = [r for r in rows if r["systeme"].get("statut") == "ok"]
    llm_executed = [r for r in rows if r["llm_seul"].get("statut") == "ok"]
    in_scope = [r for r in executed if r["articles_reference"]]
    out_scope = [r for r in executed if not r["articles_reference"]]
    dated = [r for r in executed if r.get("date_faits")]

    expected_count = sum(len(r["articles_reference"]) for r in in_scope)
    correct_count = sum(len(r["systeme"].get("citations_correctes", [])) for r in in_scope)
    returned_count = sum(len(r["systeme"].get("citations", [])) for r in executed)

    metrics = {
        "questions_total": len(questions),
        "systeme_execute": len(executed),
        "llm_seul_execute": len(llm_executed),
        "citations_correctes": correct_count,
        "citations_reference_attendues": expected_count,
        "rappel_citations_reference": correct_count / expected_count if expected_count else None,
        "precision_citations_reference": correct_count / returned_count if returned_count else None,
        "refus_corrects": sum(bool(r["systeme"].get("refus")) for r in out_scope),
        "questions_hors_corpus": len(out_scope),
        "refus_a_tort": sum(bool(r["systeme"].get("refus")) for r in in_scope),
        "questions_dans_corpus": len(in_scope),
        "versions_datees_correctes_automatiquement": sum(
            r["systeme"].get("version_datee", {}).get("statut") == "correcte"
            for r in dated
        ),
        "questions_datees": len(dated),
        "appels_llm_systeme": sum(r["systeme"].get("appels_llm", 0) for r in rows),
        "appels_llm_seul": sum(r["llm_seul"].get("appels_llm", 0) for r in rows),
        "cache_hits_systeme": sum(bool(r["systeme"].get("cache")) for r in rows),
        "cache_hits_llm_seul": sum(bool(r["llm_seul"].get("cache")) for r in rows),
    }

    payload = {
        "modele": rag.DEFAULT_MODEL,
        "prefixe_llm_seul": PREFIX,
        "temperature": 0,
        "date_execution": datetime.now().astimezone().isoformat(timespec="seconds"),
        "cache": "Cache natif partagé via src.rag.repondre.generate_answer, clés distinctes.",
        "quota_atteint": quota_stop,
        "raison_arret_quota": quota_reason,
        "metriques": metrics,
        "resultats": rows,
    }
    JSON_OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    write_markdown(payload)
    return payload


def pct(value):
    return "—" if value is None else f"{value:.1%}"


def write_markdown(payload):
    m = payload["metriques"]
    lines = [
        "# Évaluation comparative — 32 questions",
        "",
        f"- Date : {payload['date_execution']}",
        f"- Modèle : {payload['modele']}",
        f"- Température : {payload['temperature']}",
        f"- Préfixe LLM seul : {PREFIX}",
        "- LLM seul : aucun document fourni.",
        f"- Quota Groq atteint : {'oui' if payload['quota_atteint'] else 'non'}",
    ]
    if payload.get("raison_arret_quota"):
        lines += ["", f"> {payload['raison_arret_quota']}"]

    lines += [
        "",
        "## Indicateurs Jurideazor",
        "",
        "| Indicateur | Résultat |",
        "|---|---:|",
        f"| Questions du jeu | {m['questions_total']} |",
        f"| Questions système exécutées | {m['systeme_execute']} |",
        f"| Citations de référence correctes | {m['citations_correctes']} / {m['citations_reference_attendues']} |",
        f"| Rappel des citations | {pct(m['rappel_citations_reference'])} |",
        f"| Précision des citations | {pct(m['precision_citations_reference'])} |",
        f"| Refus corrects hors corpus | {m['refus_corrects']} / {m['questions_hors_corpus']} |",
        f"| Refus à tort dans le corpus | {m['refus_a_tort']} / {m['questions_dans_corpus']} |",
        f"| Versions datées correctes automatiquement | {m['versions_datees_correctes_automatiquement']} / {m['questions_datees']} |",
        f"| Appels LLM système | {m['appels_llm_systeme']} |",
        f"| Appels LLM seul | {m['appels_llm_seul']} |",
        f"| Cache hits système / LLM seul | {m['cache_hits_systeme']} / {m['cache_hits_llm_seul']} |",
        "",
        "> Les citations sont comparées aux articles de référence de questions.json. Les cas datés écartés comme abrogés restent détaillés pour validation humaine.",
        "",
        "## Résumé par question",
        "",
        "| ID | Date des faits | Système | Refus | Citations correctes | Version datée | Appels système | Appels LLM seul |",
        "|---|---|---|---|---:|---|---:|---:|",
    ]
    for r in payload["resultats"]:
        s, l = r["systeme"], r["llm_seul"]
        lines.append(
            f"| {r['id']} | {r.get('date_faits') or '—'} | {s.get('statut', '—')} "
            f"| {s.get('refus', '—')} | {len(s.get('citations_correctes', []))}/{len(r['articles_reference'])} "
            f"| {s.get('version_datee', {}).get('statut', '—')} "
            f"| {s.get('appels_llm', 0)} | {l.get('appels_llm', 0)} |"
        )

    lines += ["", "## Réponses détaillées", ""]
    for r in payload["resultats"]:
        s, l = r["systeme"], r["llm_seul"]
        lines += [
            f"### {r['id']} — {r.get('titre', '')}",
            "",
            f"- Langue : {r['langue']}",
            f"- Date des faits : {r.get('date_faits') or 'non précisée'}",
            f"- Articles de référence : {', '.join(r['articles_reference']) or 'aucun (hors corpus)'}",
            "",
            "**Question**",
            "",
            r["question"],
            "",
            "**Système Jurideazor**",
            "",
        ]
        if s.get("answer") is not None:
            lines += [
                s["answer"],
                "",
                f"- Refus : {s.get('refus')}",
                f"- Citations : {', '.join(s.get('citations', [])) or 'aucune'}",
                f"- Citations correctes : {', '.join(s.get('citations_correctes', [])) or 'aucune'}",
                f"- Citations inattendues : {', '.join(s.get('citations_inattendues', [])) or 'aucune'}",
                f"- Appels LLM : {s.get('appels_llm', 0)} ; cache : {s.get('cache', False)}",
                f"- Version datée : {json.dumps(s.get('version_datee', {}), ensure_ascii=False)}",
            ]
        else:
            lines.append(f"Non exécuté : {s.get('raison', s.get('statut', 'inconnu'))}")

        lines += ["", "**LLM seul — sans documents**", ""]
        if l.get("answer") is not None:
            lines += [
                l["answer"],
                "",
                f"- Appels LLM : {l.get('appels_llm', 0)} ; cache : {l.get('cache', False)}",
            ]
        else:
            lines.append(f"Non exécuté : {l.get('raison', l.get('statut', 'inconnu'))}")
        lines.append("")

    MD_OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--force",
        action="store_true",
        help="Ignorer les caches et régénérer les réponses.",
    )
    args = parser.parse_args()
    payload = run(force=args.force)
    m = payload["metriques"]
    print("\nÉvaluation terminée.")
    print(f"Questions : {m['questions_total']} ; système exécuté : {m['systeme_execute']}")
    print(f"Appels LLM système : {m['appels_llm_systeme']}")
    print(f"Appels LLM seul : {m['appels_llm_seul']}")
    print(f"JSON : {JSON_OUT}")
    print(f"Markdown : {MD_OUT}")
    if payload["quota_atteint"]:
        print("Quota Groq quotidien (TPD) atteint : relancer plus tard sans --force pour reprendre grâce au cache.")


if __name__ == "__main__":
    main()
