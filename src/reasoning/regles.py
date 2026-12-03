
import json
import calendar
from pathlib import Path
from datetime import date


# Chemin vers le graphe juridique
ROOT = Path(__file__).resolve().parents[2]
GRAPH_PATH = ROOT / "data" / "graph" / "graphe.json"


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


def convertir_date(valeur):
    """Convertit une date ISO (YYYY-MM-DD) en objet date."""
    if isinstance(valeur, date):
        return valeur

    return date.fromisoformat(str(valeur))


def version_en_vigueur(article_id, date_reference):
    """
    Recherche la version disponible d'un article à une date donnée.

    Les modifications partielles sont signalées séparément :
    elles ne sont pas présentées comme un texte consolidé.
    """
    noeuds, relations = charger_graphe()
    date_reference = convertir_date(date_reference)

    article = noeuds.get(article_id)

    if not article or article.get("classe") != "Article":
        return {
            "statut": "article_introuvable",
            "article": article_id
        }

    versions = []

    for relation in relations:
        if (
            relation.get("relation") == "a_version"
            and relation.get("source") == article_id
        ):
            version = noeuds.get(relation.get("cible"))

            if not version:
                continue

            edition = version.get("edition")

            try:
                date_edition = date(int(edition), 1, 1)
            except (ValueError, TypeError):
                continue

            if date_edition <= date_reference:
                versions.append(version)

    if not versions:
        return {
            "statut": "version_non_disponible",
            "article": article_id,
            "date": date_reference.isoformat()
        }

    versions.sort(
        key=lambda v: int(v.get("edition", 0)),
        reverse=True
    )

    version = versions[0]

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
        "edition": version.get("edition"),
        "langue": version.get("langue"),
        "contenu": version.get("contenu"),
        "date_reference": date_reference.isoformat(),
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
    """Vérifie si un article est abrogé à une date donnée."""
    noeuds, relations = charger_graphe()
    date_reference = convertir_date(date_reference)

    if article_id not in noeuds:
        return {
            "abroge": False,
            "statut": "article_introuvable",
            "article": article_id
        }

    abrogations = []

    for relation in relations:
        if (
            relation.get("relation") == "abroge"
            and relation.get("cible") == article_id
            and relation.get("date")
        ):
            date_abrogation = convertir_date(relation["date"])

            if date_abrogation <= date_reference:
                abrogations.append(relation)

    if not abrogations:
        return {
            "abroge": False,
            "article": article_id,
            "date_reference": date_reference.isoformat()
        }

    abrogation = min(
        abrogations,
        key=lambda r: convertir_date(r["date"])
    )

    return {
        "abroge": True,
        "article": article_id,
        "date_reference": date_reference.isoformat(),
        "source_abrogation": abrogation.get("source"),
        "date_abrogation": abrogation.get("date"),
        "jo": abrogation.get("jo")
    }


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
