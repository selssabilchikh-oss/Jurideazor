"""Évaluation des 32 questions : système Jurideazor, puis LLM seul."""
from __future__ import annotations
import argparse, json, re, sys
from datetime import datetime
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
QUESTIONS = ROOT / "eval" / "questions.json"
OUT_MD = ROOT / "eval" / "resultats_32.md"
OUT_JSON = ROOT / "eval" / "resultats_32.json"
MODEL = "openai/gpt-oss-120b"
PREFIX = "[jurideazor-question-libre-v2]"
OUT_IDS = {"Q10", "Q18", "Q19", "Q20"}

def load_questions():
    data = json.loads(QUESTIONS.read_text(encoding="utf-8"))
    if not isinstance(data, list) or len(data) != 32:
        raise ValueError("eval/questions.json doit contenir exactement 32 questions.")
    if len({x.get("id") for x in data}) != 32:
        raise ValueError("Les identifiants des 32 questions doivent être uniques.")
    return data

def refs_expected(item):
    refs = set()
    for ref in item.get("articles_reference") or []:
        if len(ref) >= 2 and str(ref[0]).strip().casefold() == "loi 90-11":
            number = re.sub(r"\s+", " ", str(ref[1]).strip().lower())
            refs.add(f"loi:90-11/art:{number}")
    return refs

def reference_date(item):
    if item.get("date_faits"):
        return str(item["date_faits"])
    match = re.search(r"\b((?:19|20)\d{2})\b", str(item.get("question", "")))
    return f"{match.group(1)}-01-01" if match else None

def llm_prompt(question, language):
    lang = "arabe" if language == "ar" else "français"
    return (f"{PREFIX}\nTu es un assistant juridique sur le droit du travail algérien. "
            "Tu ne reçois aucun document ni extrait du corpus. N'invente pas de références ; "
            "signale les incertitudes.\nQUESTION : " + question + f"\nRéponds en {lang}.")

def temporal_result(item, result, ref_date):
    if item.get("niveau") != "datée":
        return {"applicable": False, "correcte": None, "detail": "Question non datée."}
    if not ref_date:
        return {"applicable": True, "correcte": None, "detail": "Date absente."}
    versions = result.get("versions") or []
    if versions:
        checks = []
        for v in versions:
            start, end = v.get("date_debut"), v.get("date_fin")
            checks.append({"article": v.get("article"), "date_debut": start, "date_fin": end,
                           "valide_a_date": bool(start and str(start) <= ref_date and
                                                 (not end or ref_date < str(end)))})
        return {"applicable": True, "correcte": all(x["valide_a_date"] for x in checks),
                "detail": checks}
    text = (str(result.get("reponse_courte", "")) + " " +
            str(result.get("explication", ""))).casefold()
    trace = " ".join(str(x.get("detail", "")) for x in result.get("trace", []))
    explicitly_abrogated = ("abrog" in text or "pas en vigueur" in text or
                            "ne sont pas en vigueur" in text or "0 retenu" in trace.casefold())
    return {"applicable": True, "correcte": True if explicitly_abrogated else None,
            "detail": "Aucune version retenue ; vérifier l'explication d'abrogation."}

def evaluate(item, result, ref_date):
    expected = refs_expected(item)
    actual = {str(x.get("article", "")).strip().lower()
              for x in (result.get("citations") or []) if isinstance(x, dict) and x.get("article")}
    verification = result.get("verification") or {}
    rejected = [str(x) for x in verification.get("citations_rejetees", [])]
    out = item.get("id") in OUT_IDS or item.get("niveau") == "hors"
    refused = bool(result.get("refus"))
    return {
        "attendues": sorted(expected), "citees": sorted(actual),
        "correctes": sorted(expected & actual), "manquantes": sorted(expected - actual),
        "rejetees": rejected, "citations_correctes": len(expected & actual),
        "citations_attendues": len(expected), "hors_corpus_attendu": out,
        "refus_systeme": refused, "refus_correct": out and refused,
        "faux_refus": (not out) and refused, "refus_manque": out and not refused,
        "version": temporal_result(item, result, ref_date),
    }

def run_system(items, force):
    from src.rag.repondre import repondre_question
    rows = []
    for n, item in enumerate(items, 1):
        ref_date = reference_date(item)
        try:
            answer = repondre_question(item["question"], date=ref_date,
                                       langue=item.get("langue", "fr"), force=force)
            rows.append({"id": item["id"], "question": item["question"],
                         "niveau": item.get("niveau"), "date_reference": ref_date,
                         "reponse": answer, "evaluation": evaluate(item, answer, ref_date),
                         "appels_llm": int(answer.get("appels_llm", 0) or 0),
                         "cache_hit": bool(answer.get("cache", False)), "statut": "ok"})
            print(f"[SYSTEME {n}/32] {item['id']}: OK")
        except Exception as exc:
            rows.append({"id": item["id"], "question": item["question"],
                         "niveau": item.get("niveau"), "date_reference": ref_date,
                         "reponse": None, "evaluation": None, "appels_llm": 0,
                         "cache_hit": False, "statut": "erreur",
                         "erreur": f"{type(exc).__name__}: {exc}"})
            print(f"[SYSTEME {n}/32] {item['id']}: ERREUR - {exc}")
    return rows

def run_llm_only(items, force):
    # Même générateur, même dossier de cache, même modèle et même préfixe que le RAG.
    from src.rag.repondre import DEFAULT_MODEL, generate_answer
    rows = []
    for n, item in enumerate(items, 1):
        try:
            prompt = llm_prompt(item["question"], item.get("langue", "fr"))
            answer, calls, hit, cache_file = generate_answer(
                model=DEFAULT_MODEL, prompt=prompt, force=force,
                question_id=f"LLM_SEUL_{item['id']}")
            rows.append({"id": item["id"], "answer": answer, "appels_llm": calls,
                         "cache_hit": hit, "cache_file": str(cache_file.relative_to(ROOT)),
                         "documents_fournis": 0, "statut": "ok"})
            print(f"[LLM SEUL {n}/32] {item['id']}: OK")
        except Exception as exc:
            rows.append({"id": item["id"], "answer": None, "appels_llm": 0,
                         "cache_hit": False, "documents_fournis": 0, "statut": "erreur",
                         "erreur": f"{type(exc).__name__}: {exc}"})
            print(f"[LLM SEUL {n}/32] {item['id']}: ERREUR - {exc}")
    return rows

def payload_for(items, system, llm, force):
    ev = [x["evaluation"] for x in system if x["evaluation"]]
    dated = [x["version"] for x in ev if x["version"]["applicable"]]
    return {
        "date_execution": datetime.now().astimezone().isoformat(timespec="seconds"),
        "modele": MODEL, "prefixe_prompt": PREFIX, "nombre_questions": len(items),
        "force": force, "systeme_termine": len(system) == 32 and all(x["statut"] == "ok" for x in system),
        "llm_seul_execute": llm is not None,
        "bilan_systeme": {
            "questions_ok": sum(x["statut"] == "ok" for x in system),
            "erreurs_techniques": sum(x["statut"] != "ok" for x in system),
            "appels_llm": sum(x["appels_llm"] for x in system),
            "cache_hits": sum(x["cache_hit"] for x in system),
            "citations_correctes": sum(x["citations_correctes"] for x in ev),
            "citations_attendues": sum(x["citations_attendues"] for x in ev),
            "refus_corrects": sum(x["refus_correct"] for x in ev),
            "faux_refus": sum(x["faux_refus"] for x in ev),
            "refus_manques": sum(x["refus_manque"] for x in ev),
            "questions_datees": len(dated),
            "versions_correctes": sum(x["correcte"] is True for x in dated),
            "versions_incorrectes": sum(x["correcte"] is False for x in dated),
            "versions_non_verifiables": sum(x["correcte"] is None for x in dated),
        },
        "bilan_llm_seul": None if llm is None else {
            "questions_ok": sum(x["statut"] == "ok" for x in llm),
            "erreurs_techniques": sum(x["statut"] != "ok" for x in llm),
            "appels_llm": sum(x["appels_llm"] for x in llm),
            "cache_hits": sum(x["cache_hit"] for x in llm), "documents_fournis": 0},
        "systeme": system, "llm_seul": llm,
    }

def write_reports(data):
    OUT_JSON.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    b = data["bilan_systeme"]
    lines = [
        "# Évaluation complète — 32 questions", "",
        f"- Date : {data['date_execution']}", f"- Modèle : {data['modele']}",
        f"- Préfixe commun : {data['prefixe_prompt']}", "- Cache : data/cache (générateur partagé)",
        f"- Parcours système terminé sans erreur technique : {data['systeme_termine']}",
        f"- LLM seul lancé après le système : {data['llm_seul_execute']}", "",
        "## Bilan système Jurideazor", "",
        f"- Questions traitées : {b['questions_ok']}/32",
        f"- Erreurs techniques : {b['erreurs_techniques']}",
        f"- Appels LLM : {b['appels_llm']} ; cache hits : {b['cache_hits']}",
        f"- Citations correctes : {b['citations_correctes']}/{b['citations_attendues']}",
        f"- Refus corrects (hors corpus) : {b['refus_corrects']}/4",
        f"- Faux refus : {b['faux_refus']} ; refus manqués : {b['refus_manques']}",
        f"- Questions datées : {b['questions_datees']}",
        f"- Versions correctes : {b['versions_correctes']}",
        f"- Versions incorrectes : {b['versions_incorrectes']}",
        f"- Versions non vérifiables : {b['versions_non_verifiables']}", "",
        "## Détail système", "",
        "| ID | Niveau | Date | Statut | Citations correctes | Refus attendu | Refus obtenu | Version correcte | Appels LLM | Cache |",
        "|---|---|---|---|---:|---|---|---|---:|---|",
    ]
    for row in data["systeme"]:
        m = row.get("evaluation") or {}
        v = m.get("version", {}).get("correcte")
        lines.append(f"| {row['id']} | {row.get('niveau')} | {row.get('date_reference') or '—'} "
                     f"| {row['statut']} | {m.get('citations_correctes', 0)}/{m.get('citations_attendues', 0)} "
                     f"| {m.get('hors_corpus_attendu', '—')} | {m.get('refus_systeme', '—')} "
                     f"| {'—' if v is None else ('oui' if v else 'non')} "
                     f"| {row['appels_llm']} | {'oui' if row['cache_hit'] else 'non'} |")
    lines += ["", "## Détails des réponses système", ""]
    for row in data["systeme"]:
        lines += [f"### {row['id']}", "", row["question"], ""]
        if row["statut"] != "ok":
            lines += [f"Erreur technique : {row.get('erreur', 'inconnue')}", ""]
            continue
        result, m = row["reponse"], row["evaluation"]
        lines += [
            f"- Réponse : {result.get('reponse_courte', '')}",
            f"- Citations attendues : {', '.join(m['attendues']) or 'aucune'}",
            f"- Citations retenues : {', '.join(m['correctes']) or 'aucune'}",
            f"- Citations manquantes : {', '.join(m['manquantes']) or 'aucune'}",
            f"- Citations rejetées : {', '.join(m['rejetees']) or 'aucune'}",
            f"- Refus attendu / obtenu : {m['hors_corpus_attendu']} / {m['refus_systeme']}",
            f"- Contrôle temporel : {json.dumps(m['version'], ensure_ascii=False)}", ""]
    lines += ["## Comparaison — LLM seul (sans documents)", ""]
    if data["llm_seul"] is None:
        lines.append("Non lancé : le parcours système doit d'abord terminer les 32 questions sans erreur technique.")
    else:
        lb = data["bilan_llm_seul"]
        lines += [f"- Questions réussies : {lb['questions_ok']}/32",
                  f"- Erreurs techniques : {lb['erreurs_techniques']}",
                  f"- Appels LLM : {lb['appels_llm']} ; cache hits : {lb['cache_hits']}",
                  "- Documents fournis : 0", ""]
        for row in data["llm_seul"]:
            lines += [f"### {row['id']}", ""]
            lines.append(row["answer"] if row["answer"] is not None else f"Erreur : {row.get('erreur')}")
            lines.append("")
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--force", action="store_true", help="Ignorer le cache des deux parcours.")
    args = parser.parse_args()
    items = load_questions()
    system = run_system(items, args.force)
    data = payload_for(items, system, None, args.force)
    write_reports(data)  # rapport système sauvegardé avant de démarrer le LLM seul
    if not data["systeme_termine"]:
        print("Arrêt : le parcours système n'a pas terminé les 32 questions sans erreur.")
        return 1
    llm = run_llm_only(items, args.force)
    data = payload_for(items, system, llm, args.force)
    write_reports(data)
    print(f"Rapport Markdown : {OUT_MD}")
    print(f"Rapport JSON : {OUT_JSON}")
    return 0 if all(x["statut"] == "ok" for x in llm) else 1

if __name__ == "__main__":
    raise SystemExit(main())
