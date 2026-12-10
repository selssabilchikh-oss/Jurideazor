
import json
import calendar
from pathlib import Path
from datetime import date


# Chemins des données juridiques
ROOT = Path(__file__).resolve().parents[2]
GRAPH_PATH = ROOT / "data" / "graph" / "graphe.json"
VERSIONS_PATH = ROOT / "data" / "processed" / "versions.json"


def charger_graphe():
    """Charge les noeuds et les relations du graphe."""
    with GRAPH_PATH.open("r", encoding="utf-8") as fichier:
        graphe = json.load(fichier)

    noeuds = {
        noeud["id"]: noeud
        for noeud in graphe.get("noeuds", [])
        if "id" in noeud
    }

    relations = graphe.get("relations", [])

    return noeuds, relations


def charger_versions():
    """Charge les versions juridiques depuis versions.json."""
    with VERSIONS_PATH.open("r", encoding="utf-8") as fichier:
        return json.load(fichier)


def convertir_date(valeur):
    """Convertit une date ISO (YYYY-MM-DD) en objet date."""
    if isinstance(valeur, date):
        return valeur

    return date.fromisoformat(str(valeur))


def version_en_vigueur(article_id, date_reference, langue="fr"):
    """
    Recherche la version d'un article applicable à une date donnée.

    Une version est applicable si :
    date_debut <= date_reference < date_fin

    Si date_fin est None, la version reste applicable.
    Les modifications partielles sont signalées séparément.
    """
    noeuds, relations = charger_graphe()
    date_reference = convertir_date(date_reference)

    article = noeuds.get(article_id)

    if not article or article.get("classe") != "Article":
        return {
            "statut": "article_introuvable",
            "article": article_id
        }

    toutes_versions = charger_versions()
    versions = []

    for version in toutes_versions:
        if (
            version.get("article") != article_id
            or version.get("langue") != langue
            or version.get("statut") != "disponible"
        ):
            continue

        date_debut = convertir_date(version["date_debut"])

        date_fin = (
            convertir_date(version["date_fin"])
            if version.get("date_fin")
            else None
        )

        if (
            date_debut <= date_reference
            and (date_fin is None or date_reference < date_fin)
        ):
            versions.append(version)

    if not versions:
        return {
            "statut": "version_non_disponible",
            "article": article_id,
            "date": date_reference.isoformat(),
            "langue": langue
        }

    version = max(
        versions,
        key=lambda v: convertir_date(v["date_debut"])
    )

    modifications = []

    for relation in relations:
        if (
            relation.get("relation") == "modifie"
            and relation.get("cible") == article_id
            and relation.get("date")
        ):
            date_modification = convertir_date(relation["date"])

            if date_modification <= date_reference:
                modifications.append(relation)

    derniere_modification = None

    if modifications:
        derniere_modification = max(
            modifications,
            key=lambda r: convertir_date(r["date"])
        )

    resultat = {
        "statut": "version_disponible",
        "article": article_id,
        "langue": version.get("langue"),
        "contenu": version.get("contenu"),
        "date_reference": date_reference.isoformat(),
        "date_debut": version.get("date_debut"),
        "date_fin": version.get("date_fin"),
        "texte_source": version.get("texte_source"),
        "jo": version.get("jo"),
        "page": version.get("page"),
        "nature": "version_disponible"
    }

    if derniere_modification:
        resultat["derniere_modification"] = {
            "source": derniere_modification.get("source"),
            "date": derniere_modification.get("date"),
            "jo": derniere_modification.get("jo")
        }

        resultat["nature"] = "version_avec_modification_signalee"

    return resultat




def est_abroge(article_id, date_reference):
    """
    Vérifie si un article est abrogé à une date donnée.
    Priorité à date_fin dans versions.json.
    En absence de date_fin, utilise la date de la relation du graphe.
    """
    noeuds, relations = charger_graphe()
    versions = charger_versions()
    date_reference = convertir_date(date_reference)

    if article_id not in noeuds:
        return {
            "abroge": False,
            "statut": "article_introuvable",
            "article": article_id
        }

    abrogations = [
        relation for relation in relations
        if relation.get("relation") == "abroge"
        and relation.get("cible") == article_id
    ]

    if not abrogations:
        return {
            "abroge": False,
            "article": article_id,
            "date_reference": date_reference.isoformat()
        }

    relation_abrogation = abrogations[0]

    versions_article = [
        version for version in versions
        if version.get("article") == article_id
        and version.get("statut") == "disponible"
        and version.get("date_fin")
    ]

    dates_fin = [
        convertir_date(version["date_fin"])
        for version in versions_article
    ]

    origine_date = None

    if dates_fin:
        date_abrogation = max(dates_fin)
    else:
        date_graph = relation_abrogation.get("date")

        if not date_graph:
            return {
                "abroge": None,
                "statut": "date_abrogation_indisponible",
                "article": article_id,
                "date_reference": date_reference.isoformat()
            }

        date_abrogation = convertir_date(date_graph)
        origine_date = "graphe (date de signature)"

    resultat = {
        "abroge": date_reference >= date_abrogation,
        "article": article_id,
        "date_reference": date_reference.isoformat(),
        "date_abrogation": date_abrogation.isoformat(),
        "source_abrogation": relation_abrogation.get("source"),
        "jo": relation_abrogation.get("jo")
    }

    if origine_date:
        resultat["origine_date"] = origine_date

    return resultat



def texte_prevaut(texte_a, texte_b):
    """Compare le rang juridique de deux textes."""
    noeuds, _ = charger_graphe()

    noeud_a = noeuds.get(texte_a)
    noeud_b = noeuds.get(texte_b)

    if not noeud_a or not noeud_b:
        return {
            "statut": "texte_introuvable"
        }

    rang_a = noeud_a.get("rang")
    rang_b = noeud_b.get("rang")

    if rang_a is None or rang_b is None:
        return {
            "statut": "rang_non_disponible"
        }

    if rang_a < rang_b:
        resultat = "texte_a"
    elif rang_b < rang_a:
        resultat = "texte_b"
    else:
        resultat = "indetermine"

    return {
        "statut": resultat,
        "texte_a": texte_a,
        "rang_a": rang_a,
        "texte_b": texte_b,
        "rang_b": rang_b
    }


def _ajouter_mois(date_initiale, nombre_mois):
    """Ajoute des mois en conservant le jour si possible."""
    mois_total = date_initiale.month - 1 + nombre_mois

    annee = date_initiale.year + mois_total // 12
    mois = mois_total % 12 + 1

    dernier_jour = calendar.monthrange(annee, mois)[1]
    jour = min(date_initiale.day, dernier_jour)

    return date(annee, mois, jour)


def anciennete(date_debut, date_fin):
    """Calcule une durée en années, mois et jours."""
    debut = convertir_date(date_debut)
    fin = convertir_date(date_fin)

    if fin < debut:
        raise ValueError(
            "La date de fin doit être postérieure à la date de début."
        )

    annees = fin.year - debut.year

    if _ajouter_mois(debut, annees * 12) > fin:
        annees -= 1

    date_courante = _ajouter_mois(debut, annees * 12)
    mois = 0

    while mois < 11:
        prochaine_date = _ajouter_mois(
            debut,
            annees * 12 + mois + 1
        )

        if prochaine_date > fin:
            break

        mois += 1
        date_courante = prochaine_date

    jours = (fin - date_courante).days

    return {
        "annees": annees,
        "mois": mois,
        "jours": jours
    }
