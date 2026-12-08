"""Trace d'une réponse : affiche les étapes qui mènent à la réponse pour Karim.

Pour chaque étape : ce qui est cherché, les articles et versions trouvés
(dates, texte source, JO), les règles appliquées et leur résultat, les
écarts AR/FR pris en compte, puis l'appel au LLM (cache). Aucun appel au
LLM n'est fait ici : la trace lit la chaîne et le cache existant.

Usage : python -m src.rag.trace            (écrit docs/trace_karim.md)
"""
import json
from pathlib import Path

from src.reasoning.chaines import chaine_karim
from src.reasoning.regles import anciennete, est_abroge, version_en_vigueur
from src.rag.repondre import collect_article_numbers, find_relevant_discrepancies

ROOT = Path(__file__).resolve().parents[2]
SORTIE = ROOT / "docs" / "trace_karim.md"
CACHE_DIR = ROOT / "data" / "cache"


def court(texte, n=160):
    texte = " ".join(str(texte or "").split())
    return texte if len(texte) <= n else texte[:n] + "…"


def tableau_versions(blocs):
    """blocs : liste de résumés de versions produits par chaine_karim()."""
    lignes = ["| Article | Date des faits | Méthode | Langue | Début | Fin | Texte source | JO | Extrait |",
              "|---|---|---|---|---|---|---|---|---|"]
    for bloc in blocs:
        versions = bloc.get("versions") or []
        if not versions:
            lignes.append(f"| {bloc.get('article')} | {bloc.get('date_reference')} | {bloc.get('methode')} "
                          f"| — | — | — | — | — | **aucune version trouvée** |")
        for v in versions:
            lignes.append(
                f"| {bloc.get('article')} | {bloc.get('date_reference')} | {bloc.get('methode')} "
                f"| {v.get('langue') or '—'} | {v.get('date_debut') or 'absente'} "
                f"| {v.get('date_fin') or ('en vigueur' if v.get('date_debut') else 'absente')} "
                f"| {v.get('texte_source') or '—'} | {v.get('jo') or '—'} | {court(v.get('contenu'), 90)} |")
    return "\n".join(lignes)


def rendu_resultat(resultat):
    """Met en forme le résultat d'une étape selon sa forme."""
    if isinstance(resultat, list) and resultat and isinstance(resultat[0], dict) and "versions" in resultat[0]:
        return tableau_versions(resultat)
    if isinstance(resultat, dict) and {"a_l_embauche", "a_la_rupture"} <= set(resultat):
        return ("**À l'embauche**\n\n" + tableau_versions(resultat["a_l_embauche"])
                + "\n\n**À la rupture**\n\n" + tableau_versions(resultat["a_la_rupture"]))
    if isinstance(resultat, dict) and "versions" in resultat and isinstance(resultat["versions"], dict):
        return f"Article candidat : `{resultat.get('article_candidat')}`\n\n" + tableau_versions([resultat["versions"]])
    if isinstance(resultat, list) and resultat and isinstance(resultat[0], dict) and "statut_graphe" in resultat[0]:
        lignes = ["| Article | Statut dans le graphe | Versions avec contenu |", "|---|---|---|"]
        lignes += [f"| {x.get('article')} | {x.get('statut_graphe')} | {x.get('versions_disponibles')} |" for x in resultat]
        return "\n".join(lignes)
    if isinstance(resultat, list) and all(isinstance(x, str) for x in resultat):
        return "\n".join(f"- {x}" for x in resultat)
    if isinstance(resultat, dict) and "statut_graphe" in resultat:
        return (f"Article `{resultat.get('article')}` (statut dans le graphe : {resultat.get('statut_graphe')}) : "
                f"{court(' / '.join(resultat.get('contenus') or []), 300)}")
    return "```json\n" + json.dumps(resultat, ensure_ascii=False, indent=2) + "\n```"


def regles_appliquees(debut, fin):
    """Rejoue les règles explicites sur les dates du cas, pour les montrer."""
    lignes = ["| Règle | Appel | Résultat |", "|---|---|---|"]
    for date in (debut, fin):
        r = version_en_vigueur("loi:90-11/art:12", date)
        lignes.append(f"| Version applicable | `version_en_vigueur(art. 12, {date})` | {r.get('statut')} : "
                      f"{r.get('date_debut')} → {r.get('date_fin') or 'en vigueur'}, source {r.get('texte_source')} |")
    r = est_abroge("loi:90-11/art:12", fin)
    lignes.append(f"| Abrogation | `est_abroge(art. 12, {fin})` | abrogé : {r.get('abroge')} |")
    lignes.append(f"| Ancienneté | `anciennete({debut}, {fin})` | {json.dumps(anciennete(debut, fin), ensure_ascii=False)} |")
    return "\n".join(lignes)


def appels_llm():
    fichiers = sorted(CACHE_DIR.glob("karim_*.json")) if CACHE_DIR.exists() else []
    if not fichiers:
        return "Aucune réponse en cache : lancer `python -m src.rag.repondre` pour générer la réponse (1 appel au LLM)."
    lignes = ["| Fichier de cache | Modèle | Version du prompt | Créé le | Appels pour générer |", "|---|---|---|---|---|"]
    for f in fichiers:
        c = json.loads(f.read_text(encoding="utf-8"))
        lignes.append(f"| `{f.name[:20]}…` | {c.get('model')} | {c.get('prompt_version')} | {c.get('created_at')} "
                      f"| {c.get('llm_calls_to_generate')} |")
    return "\n".join(lignes)


def main():
    chaine = chaine_karim()
    faits = chaine["faits_extraits"]
    parties = [
        "# Trace de la réponse — cas Karim", "",
        "Généré par `python -m src.rag.trace`. Montre, étape par étape, ce que le système cherche, "
        "ce qu'il trouve dans le corpus et ce qu'il transmet au LLM. La réponse finale est dans "
        "`docs/reponse_karim.md`.", "",
        "## 0. Faits extraits", "",
        "```json", json.dumps(faits, ensure_ascii=False, indent=2), "```", "",
    ]
    for etape in chaine["etapes"]:
        parties += [f"## {etape['numero']}. {etape['objectif']}", "",
                    f"Statut : **{etape['statut']}**", "",
                    rendu_resultat(etape.get("resultat")), ""]
        if etape.get("limite"):
            parties += [f"> Limite : {etape['limite']}", ""]

    parties += ["## Règles explicites appliquées (`regles.py`)", "",
                regles_appliquees(faits["date_debut"], faits["date_rupture"]), ""]

    articles = sorted(collect_article_numbers(chaine))
    parties += ["## Écarts arabe / français pris en compte", "",
                f"Articles cités dans la chaîne : {', '.join(map(str, articles))}.", "",
                find_relevant_discrepancies(set(articles)), ""]

    parties += ["## Appel au LLM", "",
                "La chaîne ci-dessus (faits, versions, limites) et les écarts AR/FR sont envoyés au LLM "
                "dans un seul prompt ; le LLM rédige la réponse au format a/b/c/d sans ajouter de règle.", "",
                appels_llm(), "",
                "## Conclusion de la chaîne", "", chaine["conclusion"], ""]

    SORTIE.write_text("\n".join(parties), encoding="utf-8")
    print(f"Trace écrite : {SORTIE}")


if __name__ == "__main__":
    main()
