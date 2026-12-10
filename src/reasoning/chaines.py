"""Raisonnement multi-etapes fonde sur le graphe Jurideazor.

Ce module orchestre des preuves deja presentes dans le corpus. Il ne genere
pas de regle juridique et ne complete jamais une information absente.
"""
from __future__ import annotations

import json
import unicodedata
from pathlib import Path
from typing import Any

from src.reasoning.regles import anciennete

ROOT = Path(__file__).resolve().parents[2]
GRAPH_PATH = ROOT / "data" / "graph" / "graphe.json"
VERSIONS_PATH = ROOT / "data" / "processed" / "versions.json"


class ErreurCorpus(ValueError):
    """Signale un corpus mal forme ou une donnee indispensable absente."""


def charger_donnees(graph_path: Path = GRAPH_PATH,
                    versions_path: Path = VERSIONS_PATH) -> tuple[dict, list, list]:
    """Charge le graphe et l'historique de versions, sans modifier les fichiers."""
    try:
        with graph_path.open(encoding="utf-8") as f:
            graphe = json.load(f)
        with versions_path.open(encoding="utf-8") as f:
            versions = json.load(f)
    except FileNotFoundError as exc:
        raise ErreurCorpus(f"Fichier du corpus introuvable : {exc.filename}") from exc
    except json.JSONDecodeError as exc:
        raise ErreurCorpus(f"JSON invalide : {exc}") from exc

    if not isinstance(graphe, dict) or not isinstance(graphe.get("noeuds"), list) or not isinstance(graphe.get("relations"), list):
        raise ErreurCorpus("Le graphe doit contenir les listes 'noeuds' et 'relations'.")
    if not isinstance(versions, list):
        raise ErreurCorpus("versions.json doit contenir une liste.")

    noeuds = {n["id"]: n for n in graphe["noeuds"] if isinstance(n, dict) and n.get("id")}
    return noeuds, graphe["relations"], versions


def _date_dans_intervalle(enregistrement: dict, date_reference: str) -> bool:
    debut = enregistrement.get("date_debut")
    fin = enregistrement.get("date_fin")
    return bool(debut and debut <= date_reference and (fin is None or date_reference < fin))


def versions_a_date(article_id: str, date_reference: str,
                    versions: list[dict] | None = None) -> list[dict]:
    """Retourne les versions dont l'intervalle de validite couvre la date.

    Contrairement a une selection par seule annee d'edition, cette fonction
    exploite date_debut/date_fin et conserve les langues separees.
    """
    if versions is None:
        _, _, versions = charger_donnees()
    resultats = [dict(v) for v in versions
                 if v.get("article") == article_id and _date_dans_intervalle(v, date_reference)]
    return sorted(resultats, key=lambda v: (v.get("langue", ""), v.get("date_debut", "")))


def _articles_lies(noeuds: dict, relations: list, article_id: str,
                   relation: str, sens: str = "sortant") -> list[dict]:
    """Liste les articles relies a un article par une relation donnee."""
    resultat = []
    for r in relations:
        if r.get("relation") != relation:
            continue
        if sens == "sortant" and r.get("source") == article_id:
            autre = r.get("cible")
        elif sens == "entrant" and r.get("cible") == article_id:
            autre = r.get("source")
        else:
            continue
        resultat.append({"id": autre, "noeud": noeuds.get(autre),
                         "date": r.get("date"), "jo": r.get("jo")})
    return resultat


def question_competence(question_id: str,
                        graph_path: Path = GRAPH_PATH) -> dict:
    """Execute une question de competence Q4 a Q9 a partir du graphe.

    Une absence de relation est rendue comme une lacune du graphe, jamais
    comme une preuve que le fait juridique n'existe pas.
    """
    noeuds, relations, _ = charger_donnees(graph_path, VERSIONS_PATH)
    qid = question_id.upper().strip()

    if qid == "Q4":
        preuves = []
        for r in relations:
            if r.get("relation") != "applique":
                continue
            source, cible = noeuds.get(r.get("source")), noeuds.get(r.get("cible"))
            if source and cible and source.get("classe") == "Texte" and cible.get("classe") == "Article" and cible.get("texte") == "loi:90-11":
                preuves.append({"texte": source.get("id"), "titre": source.get("titre"),
                                "article": cible.get("id"), "date": r.get("date"), "jo": r.get("jo")})
        return _resultat_question(qid, preuves, "Texte —applique→ Article")

    if qid == "Q5":
        preuves = []
        for r in relations:
            if r.get("relation") == "concerne" and r.get("cible") == "notion:preavis":
                article = noeuds.get(r.get("source"))
                if article and article.get("classe") == "Article":
                    preuves.append({"article": article.get("id"), "numero": article.get("numero"),
                                    "texte": article.get("texte")})
        return _resultat_question(qid, preuves, "Article —concerne→ notion:preavis")

    if qid == "Q6":
        preuves = []
        cible = "loi:90-11/art:73"
        for r in relations:
            if r.get("relation") == "renvoie_a" and r.get("cible") == cible:
                source = noeuds.get(r.get("source"))
                if source and source.get("classe") == "Article":
                    preuves.append({"article": source.get("id"), "numero": source.get("numero")})
        return _resultat_question(qid, preuves, "Article —renvoie_a→ loi:90-11/art:73")

    if qid == "Q7":
        article_id = "loi:90-11/art:87 bis"
        article = noeuds.get(article_id)
        if article is None:
            return {"question": qid, "statut": "donnees_insuffisantes", "preuves": [],
                    "limite": "L'article 87 bis est absent du graphe."}
        abrogations = _articles_lies(noeuds, relations, article_id, "abroge", "entrant")
        return {"question": qid, "statut": "preuve_trouvee" if abrogations else "donnees_insuffisantes",
                "article": article_id, "statut_article_dans_graphe": article.get("statut"),
                "abrogations": [{"texte_ou_article": x["id"], "date": x["date"], "jo": x["jo"]} for x in abrogations],
                "limite": None if abrogations else "Aucune relation d'abrogation entrante n'est enregistree."}

    if qid == "Q8":
        article_id = "loi:90-11/art:22"
        versions = []
        for r in relations:
            if r.get("relation") == "a_version" and r.get("source") == article_id:
                v = noeuds.get(r.get("cible"))
                if v and v.get("classe") == "Version" and v.get("langue") == "ar" and v.get("relu") is True:
                    versions.append({"version": v.get("id"), "edition": v.get("edition"),
                                     "source": v.get("source"), "relu": v.get("relu")})
        return _resultat_question(qid, versions, "Article —a_version→ Version (langue=ar, relu=true)")

    if qid == "Q9":
        preuves = []
        for r in relations:
            if r.get("relation") != "concerne" or r.get("cible") != "notion:greve":
                continue
            article = noeuds.get(r.get("source"))
            if article and article.get("classe") == "Article" and article.get("texte") == "const:2020":
                preuves.append({"article": article.get("id"), "numero": article.get("numero")})
        resultat = _resultat_question(qid, preuves, "Constitution —contient→ Article —concerne→ notion:greve")
        # Diagnostic complementaire : recherche dans les contenus des versions
        # constitutionnelles. Elle repere les candidats mais ne remplace pas
        # la relation manquante requise par la question de competence.
        candidats = {}
        for r in relations:
            if r.get("relation") != "a_version":
                continue
            article = noeuds.get(r.get("source"))
            version = noeuds.get(r.get("cible"))
            if (article and article.get("classe") == "Article"
                    and article.get("texte") == "const:2020" and version
                    and "greve" in unicodedata.normalize("NFKD", (version.get("contenu") or "").lower()).encode("ascii", "ignore").decode("ascii")):
                candidats[article["id"]] = {"article": article["id"],
                                             "numero": article.get("numero"),
                                             "version": version.get("id"),
                                             "langue": version.get("langue")}
        resultat["candidats_par_contenu_hors_chemin_ontologique"] = list(candidats.values())
        if candidats and not preuves:
            resultat["limite"] = ("Le contenu d'une version mentionne la greve, mais la relation "
                                  "Article —concerne→ notion:greve manque dans le graphe. "
                                  "La question de competence n'est donc pas validee par le seul graphe.")
        return resultat

    raise ValueError("Question inconnue. Valeurs acceptees : Q4, Q5, Q6, Q7, Q8, Q9.")


def _resultat_question(qid: str, preuves: list[dict], chemin: str) -> dict:
    return {"question": qid,
            "statut": "preuve_trouvee" if preuves else "relation_absente_du_graphe",
            "chemin": chemin,
            "nombre_preuves": len(preuves),
            "preuves": preuves,
            "limite": None if preuves else "Le graphe ne contient aucune relation correspondante ; cela ne prouve pas l'inexistence de la regle."}


def chaine_karim(graph_path: Path = GRAPH_PATH,
                 versions_path: Path = VERSIONS_PATH) -> dict:
    """Construit une chaine de preuves pour le cas-test Karim.

    Le module extrait les faits, calcule l'anciennete et rassemble les
    dispositions candidates. Il ne tranche pas une interpretation juridique
    lorsque le corpus ne contient pas la preuve necessaire.
    """
    noeuds, relations, versions = charger_donnees(graph_path, versions_path)
    debut, fin = "1995-03-01", "1998-07-01"
    duree = anciennete(debut, fin)

    articles_cdd = ["loi:90-11/art:12", "loi:90-11/art:14"]
    articles_rupture = ["loi:90-11/art:73-2", "loi:90-11/art:73-3",
                        "loi:90-11/art:73-4", "loi:90-11/art:73-5",
                        "loi:90-11/art:73-6"]

    def resume_versions(article_id: str, date_reference: str) -> dict:
        candidates = versions_a_date(article_id, date_reference, versions)
        methode = "intervalles_de_validite"
        # Les versions presentes uniquement dans le graphe sont exposees
        # comme candidates, sans confirmer leur validite a la date demandee.
        if not candidates:
            methode = "edition_du_graphe_sans_intervalle_de_validite"
            annee = int(date_reference[:4])
            for relation in relations:
                if relation.get("relation") != "a_version" or relation.get("source") != article_id:
                    continue
                version = noeuds.get(relation.get("cible"))
                if not version or version.get("classe") != "Version":
                    continue
                try:
                    edition = int(version.get("edition"))
                except (TypeError, ValueError):
                    continue
                if edition <= annee:
                    candidates.append({"langue": version.get("langue"),
                                       "date_debut": None, "date_fin": None,
                                       "texte_source": version.get("source"),
                                       "jo": None, "contenu": version.get("contenu"),
                                       "statut": "candidat_non_verifie_temporellement",
                                       "relu": version.get("relu"),
                                       "edition": version.get("edition")})

        if methode == "edition_du_graphe_sans_intervalle_de_validite" and candidates:
            statut = "candidats_non_verifies_temporellement"
        elif candidates:
            statut = "preuve_trouvee"
        else:
            statut = "version_absente_du_corpus"

        return {"article": article_id,
                "date_reference": date_reference,
                "methode": methode,
                "versions": [{"langue": v.get("langue"), "edition": v.get("edition"),
                              "date_debut": v.get("date_debut"),
                              "date_fin": v.get("date_fin"), "texte_source": v.get("texte_source"),
                              "jo": v.get("jo"), "contenu": v.get("contenu"),
                              "relu": v.get("relu"), "statut": v.get("statut")} for v in candidates],
                "statut": statut}

    versions_1995 = [resume_versions(a, debut) for a in articles_cdd]
    versions_1998 = [resume_versions(a, fin) for a in articles_cdd]
    version_art14_1995 = next(
        x for x in versions_1995 if x["article"] == "loi:90-11/art:14"
    )

    preuves_rupture = []
    for article_id in articles_rupture:
        article = noeuds.get(article_id)
        if not article:
            continue

        versions_candidates = []
        for relation in relations:
            if relation.get("relation") != "a_version" or relation.get("source") != article_id:
                continue

            version = noeuds.get(relation.get("cible"))
            if not version or version.get("classe") != "Version":
                continue

            versions_candidates.append({
                "langue": version.get("langue"),
                "edition": version.get("edition"),
                "date_debut": None,
                "date_fin": None,
                "relu": version.get("relu"),
                "contenu": version.get("contenu"),
                "statut": "candidat_non_verifie_temporellement"
            })

        preuves_rupture.append({
            "article": article_id,
            "statut_graphe": article.get("statut"),
            "statut": (
                "candidats_non_verifies_temporellement"
                if versions_candidates else "version_absente_du_graphe"
            ),
            "versions_disponibles": len(versions_candidates),
            "versions_candidates": versions_candidates,
            "contenus": [
                v["contenu"] for v in versions_candidates if v.get("contenu")
            ]
        })

    # L'article 73-5 est un candidat non verifie temporellement.
    # Les accords collectifs fixant le delai-conge sont absents du corpus.
    preavis_minimum = next(
        (x for x in preuves_rupture if x["article"] == "loi:90-11/art:73-5"),
        None
    )

    limites = [
        "Le corpus fourni ne contient pas les conventions ou accords collectifs fixant la duree minimale du delai-conge.",
        "Les faits ne precisent pas si la rupture est disciplinaire ni la qualification juridique retenue ; les articles 73-2 a 73-4 ne doivent pas etre appliques automatiquement.",
        "Les relations du graphe et les versions disponibles ne suffisent pas, a elles seules, a etablir toutes les consequences juridiques d'une succession de CDD."
    ]

    if any(
        x["article"] == "loi:90-11/art:14"
        and x["statut"] == "candidats_non_verifies_temporellement"
        for x in versions_1995 + versions_1998
    ):
        limites.append(
            "L'article 14 est conserve comme disposition candidate, mais les versions "
            "disponibles dans le graphe ne possedent pas d'intervalle de validite. "
            "La version arabe de 1990 est relue, tandis que la version francaise de "
            "1997 n'est pas relue. Leur applicabilite exacte aux dates de 1995 et 1998 "
            "ne peut donc pas etre confirmee par le corpus."
        )

    return {
        "cas": "Karim",
        "statut_global": "analyse_partielle_fondee_sur_le_corpus",
        "faits_extraits": {
            "date_debut": debut, "date_rupture": fin, "type_contrat_declare": "CDD",
            "duree_initiale_declaree_mois": 6, "poste_declare": "permanent",
            "renouvellements_declares": "plusieurs, sans interruption",
            "preavis_declare": "aucun", "motif_ecrit_declare": False
        },
        "etapes": [
            {"numero": 1, "objectif": "Extraire les faits", "statut": "preuve_trouvee",
             "resultat": {"anciennete": duree}},
            {"numero": 2, "objectif": "Examiner les regles du CDD a la date d'embauche",
             "statut": "preuve_trouvee" if any(x["statut"] == "preuve_trouvee" for x in versions_1995) else "donnees_insuffisantes",
             "resultat": versions_1995},
            {"numero": 3, "objectif": "Verifier la disposition relative au CDD irregulier et a la requalification",
             "statut": version_art14_1995["statut"],
             "resultat": {"article_candidat": "loi:90-11/art:14",
                          "versions": version_art14_1995}},
            {"numero": 4, "objectif": "Calculer l'anciennete", "statut": "preuve_trouvee", "resultat": duree},
            {"numero": 5, "objectif": "Identifier la disposition sur le delai-conge",
             "statut": "candidats_non_verifies_temporellement" if preavis_minimum and preavis_minimum["versions_disponibles"] else "donnees_insuffisantes",
             "resultat": preavis_minimum,
             "limite": "La duree chiffree est renvoyee aux accords/conventions collectifs non presents dans le corpus."},
            {"numero": 6, "objectif": "Identifier les garanties procedurales et voies de recours documentees",
             "statut": "candidats_non_verifies_temporellement" if any(x["versions_disponibles"] for x in preuves_rupture) else "donnees_insuffisantes",
             "resultat": preuves_rupture},
            {"numero": 7, "objectif": "Comparer les versions a l'embauche et a la rupture",
             "statut": "preuve_trouvee" if any(x["statut"] == "preuve_trouvee" for x in versions_1998) else "donnees_insuffisantes",
             "resultat": {"a_l_embauche": versions_1995, "a_la_rupture": versions_1998}},
            {"numero": 8, "objectif": "Citer les preuves et expliciter les limites", "statut": "limites_documentees",
             "resultat": limites}
        ],
        "conclusion": "Le corpus permet d'identifier les dispositions candidates et de calculer l'anciennete, mais ne permet pas de fixer un delai-conge chiffre ni de conclure seul sur toutes les consequences de la rupture. Aucune reponse juridique non etayee n'est produite."
    }


def executer_tout() -> dict:
    """Execute Q4-Q9 et le cas Karim pour inspection manuelle."""
    return {"questions_competence": [question_competence(f"Q{i}") for i in range(4, 10)],
            "cas_karim": chaine_karim()}


if __name__ == "__main__":
    print(json.dumps(executer_tout(), ensure_ascii=False, indent=2))
