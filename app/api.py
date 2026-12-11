"""API de la plateforme Jurideazor (FastAPI).

Lancer depuis la racine du dépôt :
    uvicorn app.api:app --reload
puis ouvrir http://localhost:8000

L'API n'invente rien : elle appelle les modules du projet
(src/rag/repondre.py, src/reasoning/regles.py) et lit le graphe et versions.json.
"""
import json
import re
import sys
from datetime import date as Date
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.reasoning.regles import est_abroge, version_en_vigueur  # noqa: E402
from src.rag import repondre as moteur  # noqa: E402

STATIC = Path(__file__).resolve().parent / "static"
GRAPHE = ROOT / "data" / "graph" / "graphe.json"
VERSIONS = ROOT / "data" / "processed" / "versions.json"

app = FastAPI(title="Jurideazor")


# ------------------------------------------------------------------ données
_cache = {}


def lire_json(path):
    if path not in _cache:
        _cache[path] = json.loads(path.read_text(encoding="utf-8-sig"))
    return _cache[path]


def noeuds():
    return {n["id"]: n for n in lire_json(GRAPHE)["noeuds"]}


def versions_datees():
    return lire_json(VERSIONS)


def lien_jo(jo, langue="fr"):
    """« JO n° 17 du 25/04/1990 » -> lien du PDF sur joradp.dz."""
    m = re.search(r"n°\s*(\d+).*?(\d{4})", jo or "")
    if not m:
        return None
    numero, annee = int(m.group(1)), m.group(2)
    dossier, lettre = ("jo-arabe", "A") if langue == "ar" else ("jo-francais", "F")
    return f"https://www.joradp.dz/FTP/{dossier}/{annee}/{lettre}{annee}{numero:03d}.pdf"


# ------------------------------------------------------------------ santé
@app.get("/api/sante")
def sante():
    n = noeuds()
    classes = {}
    for x in n.values():
        classes[x.get("classe")] = classes.get(x.get("classe"), 0) + 1
    return {
        "noeuds": len(n),
        "relations": len(lire_json(GRAPHE)["relations"]),
        "classes": classes,
        "versions_datees": len(versions_datees()),
        "moteur_general": hasattr(moteur, "repondre_question"),
        "questions_evaluation": list(moteur.QUESTION_IDS),
    }


# ------------------------------------------------------------------ article
@app.get("/api/article/{article_id:path}")
def article(article_id: str, date: str | None = None, langue: str = "fr"):
    n = noeuds()
    if article_id not in n:
        raise HTTPException(404, f"Article introuvable : {article_id}")
    d = date or Date.today().isoformat()
    noeud = n[article_id]
    v = version_en_vigueur(article_id, d, langue=langue)
    ab = est_abroge(article_id, d)

    if v.get("statut") != "version_disponible":
        # Pas de version datée : on montre l'édition du graphe, sans dates.
        editions = [n[r["cible"]] for r in lire_json(GRAPHE)["relations"]
                    if r.get("relation") == "a_version" and r.get("source") == article_id
                    and n.get(r["cible"], {}).get("langue") == langue
                    and n.get(r["cible"], {}).get("origine") != "versions.json"]
        ed = max(editions, key=lambda e: str(e.get("edition", "")), default={})
        v = {"statut": "edition_sans_dates", "contenu": ed.get("contenu"),
             "edition": ed.get("edition"), "relu": ed.get("relu"), "source": ed.get("source")}

    return {
        "article": article_id,
        "numero": noeud.get("numero"),
        "texte": article_id.split("/art:")[0],
        "statut_graphe": noeud.get("statut"),
        "divergence_ar_fr": noeud.get("divergence_ar_fr"),
        "date": d,
        "langue": langue,
        "version": v,
        "abrogation": ab,
        "lien_jo": lien_jo(v.get("jo"), langue),
    }


@app.get("/api/versions-suivies")
def versions_suivies():
    articles = sorted({v["article"] for v in versions_datees()},
                      key=lambda a: [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", a)])
    return articles


@app.get("/api/versions/{article_id:path}")
def versions(article_id: str, langue: str = "fr"):
    vs = [v for v in versions_datees() if v.get("article") == article_id and v.get("langue") == langue]
    if not vs:
        raise HTTPException(404, f"Aucune version datée pour {article_id}")
    return sorted(vs, key=lambda v: v["date_debut"])


# ------------------------------------------------------------------ code (navigation)
def cle_numero(num):
    """« 12 bis » -> (12, 'bis') pour trier les articles dans l'ordre du texte."""
    m = re.match(r"(\d+)(.*)", str(num or ""))
    return (int(m.group(1)), m.group(2).strip()) if m else (10**6, str(num))


@app.get("/api/code")
def code():
    """Tous les articles du graphe, avec le dernier contenu FR et AR, pour la page « Code du travail »."""
    n = noeuds()
    suivis = {v["article"] for v in versions_datees()}
    editions = {}
    for r in lire_json(GRAPHE)["relations"]:
        if r.get("relation") != "a_version":
            continue
        v = n.get(r["cible"], {})
        if v.get("origine") == "versions.json" or not v.get("contenu"):
            continue
        cle = (r["source"], v.get("langue"))
        if str(v.get("edition", "")) >= str(editions.get(cle, {}).get("edition", "")):
            editions[cle] = v
    articles = []
    for x in n.values():
        if x.get("classe") != "Article":
            continue
        fr, ar = editions.get((x["id"], "fr"), {}), editions.get((x["id"], "ar"), {})
        articles.append({
            "id": x["id"], "texte": x["id"].split("/art:")[0], "numero": x.get("numero"),
            "titre": x.get("titre"), "chapitre": x.get("chapitre"), "statut": x.get("statut"),
            "divergence_ar_fr": x.get("divergence_ar_fr"), "datee": x["id"] in suivis,
            "fr": fr.get("contenu"), "fr_edition": fr.get("edition"),
            "ar": ar.get("contenu"), "ar_edition": ar.get("edition"), "ar_relu": ar.get("relu"),
        })
    articles.sort(key=lambda a: (a["texte"], cle_numero(a["numero"])))
    textes = {x["id"]: x for x in n.values() if x.get("classe") == "Texte"}
    return {"textes": {t: {"titre": textes.get(t, {}).get("titre"), "jo": textes.get(t, {}).get("jo"),
                           "rang": textes.get(t, {}).get("rang")}
                       for t in sorted({a["texte"] for a in articles})},
            "articles": articles}


@app.get("/api/liens/{article_id:path}")
def liens(article_id: str):
    """Relations juridiques (modifie, ajoute, abroge, applique, renvoie_a, concerne) d'un article."""
    n = noeuds()
    out = []
    for r in lire_json(GRAPHE)["relations"]:
        if r.get("relation") == "a_version":
            continue
        if article_id in (r.get("source"), r.get("cible")):
            sortant = r.get("source") == article_id
            autre = r["cible"] if sortant else r["source"]
            out.append({"relation": r["relation"], "sens": "sortant" if sortant else "entrant",
                        "autre": autre, "libelle": n.get(autre, {}).get("libelle_fr"),
                        "date": r.get("date"), "jo": r.get("jo")})
    return sorted(out, key=lambda x: (x["date"] or "", x["relation"]))


# ------------------------------------------------------------------ écarts AR / FR
ECARTS = ROOT / "docs" / "ecarts_ar_fr.md"


def tableau_md(texte, entete):
    """Lit le tableau Markdown qui commence par la ligne d'en-tête donnée."""
    lignes = texte.splitlines()
    debut = next((i for i, l in enumerate(lignes) if l.strip().startswith(entete)), None)
    if debut is None:
        return []
    cles = [c.strip() for c in lignes[debut].strip().strip("|").split("|")]
    out = []
    for l in lignes[debut + 2:]:
        if not l.strip().startswith("|"):
            break
        cellules = [c.strip() for c in l.strip().strip("|").split("|")]
        out.append(dict(zip(cles, cellules)))
    return out


@app.get("/api/ecarts")
def ecarts():
    """Écarts AR/FR lus dans docs/ecarts_ar_fr.md (une seule source de vérité, pas de copie)."""
    if not ECARTS.exists():
        raise HTTPException(404, "docs/ecarts_ar_fr.md introuvable.")
    texte = ECARTS.read_text(encoding="utf-8-sig")
    lots = tableau_md(texte, "| Lot")
    liste = []
    for e in tableau_md(texte, "| Art."):
        num = e.get("Art.", "")
        liste.append({
            "article": f"loi:90-11/art:{num}", "numero": num, "objet": e.get("Objet"),
            "page_ar": e.get("Arabe (p.)"), "page_fr": e.get("Français (p.)"),
            "ar": e.get("Arabe", "").strip("« »"), "fr": e.get("Français", "").strip("« »"),
            "lecture": e.get("Lecture"),
        })
    m = re.search(r"\*\*Bilan : (.+?)\*\*", texte)
    limites = re.findall(r"^- (.+)$", texte.split("## Limites")[-1], re.M) if "## Limites" in texte else []
    return {"jo": "JO n° 17 du 25/04/1990", "pdf_ar": lien_jo("JO n° 17 du 25/04/1990", "ar"),
            "pdf_fr": lien_jo("JO n° 17 du 25/04/1990", "fr"), "bilan": m.group(1) if m else None,
            "lots": lots, "ecarts": liste, "limites": limites,
            "verifies": sum(int(l.get("Articles vérifiés") or 0) for l in lots)}


# ------------------------------------------------------------------ graphe
@app.get("/api/graphe/stats")
def graphe_stats():
    n = noeuds()
    classes, relations = {}, {}
    for x in n.values():
        classes[x.get("classe")] = classes.get(x.get("classe"), 0) + 1
    for r in lire_json(GRAPHE)["relations"]:
        relations[r.get("relation")] = relations.get(r.get("relation"), 0) + 1
    articles = sorted((x["id"] for x in n.values() if x.get("classe") == "Article"),
                      key=lambda i: (i.split("/art:")[0], cle_numero(i.split("/art:")[-1])))
    return {"classes": classes, "relations": relations, "articles": articles}


@app.get("/api/graphe/voisinage/{noeud_id:path}")
def voisinage(noeud_id: str, profondeur: int = 1, versions: bool = False, limite: int = 90):
    """Sous-graphe autour d'un nœud (sans les nœuds Version, sauf versions=true)."""
    n = noeuds()
    if noeud_id not in n:
        raise HTTPException(404, f"Nœud introuvable : {noeud_id}")
    rels = [r for r in lire_json(GRAPHE)["relations"]
            if versions or r.get("relation") != "a_version"]
    garde, frontiere = {noeud_id}, {noeud_id}
    for _ in range(max(1, min(profondeur, 3))):
        suivante = set()
        for r in rels:
            for a, b in ((r["source"], r["cible"]), (r["cible"], r["source"])):
                # « contient » relie un texte à tous ses articles : on ne le suit
                # qu'à partir du nœud central, sinon tout le texte entre au niveau 2.
                if r.get("relation") == "contient" and a != noeud_id:
                    continue
                if a in frontiere and b not in garde and b in n:
                    suivante.add(b)
        for x in sorted(suivante):
            if len(garde) >= limite:
                break
            garde.add(x)
        frontiere = suivante
    champs = ("classe", "numero", "statut", "titre", "chapitre", "libelle_fr", "libelle_ar",
              "langue", "edition", "type", "date", "jo", "rang", "divergence_ar_fr")
    return {
        "centre": noeud_id,
        "noeuds": [{"id": i, **{k: n[i][k] for k in champs if k in n[i]}} for i in sorted(garde)],
        "relations": [{k: r.get(k) for k in ("source", "relation", "cible", "date", "jo")}
                      for r in rels if r["source"] in garde and r["cible"] in garde],
        "tronque": len(garde) >= limite,
    }


# ------------------------------------------------------------------ qualité
RESULTATS = ROOT / "eval" / "resultats"
CORRECTION = RESULTATS / "correction_raisonnement.json"
RAISONNEMENT_BRUT = ROOT / "eval" / "resultats_raisonnement.json"
K_RECHERCHE = 5


def metriques_recherche(lignes):
    """Mêmes formules que eval/run_eval.py (Hit@5, Recall@5, MRR, refus)."""
    dans = [d for d in lignes if not d.get("hors")]
    hors = [d for d in lignes if d.get("hors")]
    m = {"n": len(dans), "n_hors": len(hors)}
    if dans:
        m["hit"] = sum(d.get("rang") is not None for d in dans) / len(dans)
        m["recall"] = sum(d["trouves"] / d["n_refs"] for d in dans if d.get("n_refs")) / len(dans)
        m["mrr"] = sum(1 / d["rang"] for d in dans if d.get("rang")) / len(dans)
        m["faux_refus"] = sum(bool(d.get("refuse")) for d in dans) / len(dans)
    if hors:
        m["vrais_refus"] = sum(bool(d.get("refuse")) for d in hors) / len(hors)
    return m


@app.get("/api/qualite")
def qualite():
    recherche = {}
    for nom in ("bm25", "semantic"):
        f = RESULTATS / f"{nom}.json"
        if not f.exists():
            continue
        lignes = json.loads(f.read_text(encoding="utf-8-sig"))
        par_langue = {lg: metriques_recherche([d for d in lignes if d.get("langue") == lg])
                      for lg in sorted({d.get("langue") for d in lignes if d.get("langue")})}
        recherche[nom] = {
            "global": metriques_recherche(lignes), "par_langue": par_langue,
            "rates": [d["id"] for d in lignes if not d.get("hors") and d.get("rang") is None],
            "date": Date.fromtimestamp(f.stat().st_mtime).isoformat(),
        }

    raisonnement = {"disponible": False, "questions": list(moteur.QUESTION_IDS)}
    if CORRECTION.exists():
        c = json.loads(CORRECTION.read_text(encoding="utf-8-sig"))
        qs = c.get("questions", [])
        sys_ok = [q for q in qs if (q.get("systeme") or {}).get("correcte") is True]
        llm = [q for q in qs if q.get("llm_seul")]
        llm_ok = [q for q in llm if q["llm_seul"].get("correcte") is True]
        jugements = len(qs) + len(llm)
        desaccords = sum(len(q.get("desaccords", [])) for q in qs)
        raisonnement = {
            "disponible": True, **{k: c.get(k) for k in ("date", "modele", "prompt_version", "correctrices")},
            "questions": qs,
            "systeme": {"k": len(sys_ok), "n": len(qs)},
            "llm_seul": {"k": len(llm_ok), "n": len(llm)},
            "accord": {"k": jugements - desaccords, "n": jugements},
        }
    comparaison_brute = {"disponible": False, "questions": []}
    if RAISONNEMENT_BRUT.exists():
        brut = json.loads(RAISONNEMENT_BRUT.read_text(encoding="utf-8-sig"))
        questions_brutes = []
        for r in brut.get("resultats", []):
            sys_rep = r.get("systeme") or {}
            llm_rep = r.get("llm_seul") or {}
            questions_brutes.append({
                "id": r.get("id"),
                "question": r.get("question"),
                "llm_applicable": r.get("llm_applicable", False),
                "systeme": {
                    "statut": sys_rep.get("statut"),
                    "answer": sys_rep.get("answer"),
                    "cache_hit": sys_rep.get("cache_hit"),
                },
                "llm_seul": {
                    "statut": llm_rep.get("statut"),
                    "answer": llm_rep.get("answer"),
                    "raison": llm_rep.get("raison"),
                },
            })
        comparaison_brute = {
            "disponible": True,
            "model": brut.get("model"),
            "prompt_version": brut.get("prompt_version"),
            "date_execution": brut.get("date_execution"),
            "nombre_questions": brut.get("nombre_questions"),
            "nombre_cache_hits_systeme": brut.get("nombre_cache_hits_systeme"),
            "nombre_appels_llm_seul": brut.get("nombre_appels_llm_seul"),
            "questions": questions_brutes,
        }

    return {
        "recherche": recherche,
        "raisonnement": raisonnement,
        "comparaison_brute": comparaison_brute,
        "k": K_RECHERCHE,
    }


# ------------------------------------------------------------------ réponse
class Question(BaseModel):
    question: str | None = None
    question_id: str | None = None
    date: str | None = None
    langue: str = "fr"


def date_citation(chain, question_id):
    if question_id == "KARIM":
        return chain.get("faits_extraits", {}).get("date_debut")
    return chain.get("date_faits")


STATUTS_OK = {"preuve_trouvee", "version_disponible", "limites_documentees"}


def trace(chain):
    """Étapes lisibles, chacune avec ok=True (preuve trouvée) ou False (manque, limite)."""
    if "etapes" in chain:  # Karim
        return [{"texte": e["objectif"], "ok": e["statut"] in STATUTS_OK, "detail": e["statut"]}
                for e in chain["etapes"]]
    if "chemin" in chain:  # question de compétence
        out = [{"texte": f"Chemin : {chain['chemin']}", "ok": True, "detail": ""},
               {"texte": f"{chain.get('nombre_preuves', 0)} preuve(s) dans le graphe",
                "ok": chain.get("statut") == "preuve_trouvee", "detail": chain.get("statut", "")}]
        if chain.get("limite"):
            out.append({"texte": "Limite signalée", "ok": False, "detail": chain["limite"]})
        return out
    if "versions" in chain:  # question datée
        out = [{"texte": f"Date des faits : {chain.get('date_faits')}", "ok": True, "detail": ""},
               {"texte": f"Article : {chain.get('article')}", "ok": True, "detail": ""}]
        for lg, v in chain["versions"].items():
            ok = v.get("statut") == "version_disponible"
            out.append({"texte": f"Version {lg} : {v.get('date_debut', '?')} → {v.get('date_fin') or 'en vigueur'}" if ok
                        else f"Version {lg} : indisponible", "ok": ok, "detail": v.get("statut", "")})
        ab = chain.get("abrogation", {})
        out.append({"texte": "Abrogé à cette date" if ab.get("abroge") else "Pas abrogé à cette date",
                    "ok": not ab.get("abroge"), "detail": f"effet : {ab.get('date_abrogation', '—')}"})
        return out
    return []


@app.post("/api/repondre")
def repondre(q: Question):
    qid = (q.question_id or "").strip().upper()
    if qid:
        if qid not in moteur.QUESTION_IDS:
            raise HTTPException(400, f"Identifiant inconnu : {qid}")
        r = moteur.repondre(qid)
        d = date_citation(r["chain"], qid)
        citations = [{"article": f"loi:90-11/art:{num}", "date": d}
                     for num in sorted(moteur.collect_article_numbers(r["chain"]))]
        return {
            "mode": "evaluation", "question_id": qid, "question": r["question"],
            "langue": r["langue"], "reponse": r["answer"], "citations": citations,
            "trace": trace(r["chain"]), "ecarts": r["discrepancies"],
            "appels_llm": r["llm_calls"], "cache": r["cache_hit"],
        }

    if not q.question or not q.question.strip():
        raise HTTPException(400, "Question vide.")
    if not hasattr(moteur, "repondre_question"):
        raise HTTPException(501, "Le moteur général (question libre) n'est pas encore branché. "
                                 "Essayez un des exemples.")
    r = moteur.repondre_question(q.question, date=q.date, langue=q.langue)
    return {"mode": "general", **r}


# ------------------------------------------------------------------ pages
app.mount("/static", StaticFiles(directory=STATIC), name="static")


@app.get("/")
def index():
    return FileResponse(STATIC / "index.html")
