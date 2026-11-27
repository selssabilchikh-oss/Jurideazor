from __future__ import annotations

import json
import re
from pathlib import Path
from collections import Counter

import networkx as nx


# --------------------------------------------------
# 1. CHEMINS
# --------------------------------------------------

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "processed"
GRAPH_DIR = ROOT / "data" / "graph"

GRAPH_DIR.mkdir(parents=True, exist_ok=True)


def lire_json(path: Path):
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


ONTO = lire_json(GRAPH_DIR / "ontologie.json")

TEXTES = lire_json(DATA / "textes.json")
ARTICLES = lire_json(DATA / "articles.json")
ARTICLES_SOURCES = lire_json(DATA / "articles_sources.json")
CONSTITUTION = lire_json(DATA / "constitution.json")
ORDONNANCE_96 = lire_json(DATA / "ordonnance_96_21_ar.json")
RELATIONS = lire_json(DATA / "relations.json")
RELATIONS_ENTITES = lire_json(DATA / "relations_entites.json")

MAPPING_TEXTES = ONTO["textes_articles"]
NOTIONS = ONTO["notions"]

G = nx.MultiDiGraph()

warnings = []


# --------------------------------------------------
# 2. FONCTIONS UTILITAIRES
# --------------------------------------------------

def ajouter_noeud(node_id, classe, **attrs):
    """Ajoute un noeud sans écraser un noeud déjà existant."""
    if G.has_node(node_id):
        if G.nodes[node_id].get("classe") != classe:
            warnings.append(
                f"Classe différente pour le noeud {node_id}"
            )
        return

    G.add_node(
        node_id,
        classe=classe,
        **attrs
    )


def ajouter_relation(source, cible, relation, **attrs):
    """Ajoute une relation uniquement si ses deux noeuds existent."""
    if not G.has_node(source):
        warnings.append(f"Source inexistante : {source}")
        return False

    if not G.has_node(cible):
        warnings.append(f"Cible inexistante : {cible}")
        return False

    G.add_edge(
        source,
        cible,
        relation=relation,
        **attrs
    )
    return True


def parent_article(article_id):
    return article_id.split("/art:", 1)[0]


def creer_id_article(texte, numero):
    texte_id = MAPPING_TEXTES.get(texte)

    if not texte_id:
        warnings.append(f"Texte non mappé : {texte}")
        return None

    if numero is None:
        return None

    return f"{texte_id}/art:{str(numero).strip()}"


def edition_valide(edition):
    return bool(re.fullmatch(r"\d{4}", str(edition)))


# --------------------------------------------------
# 3. NOEUDS TEXTE
# --------------------------------------------------

for texte in TEXTES:
    node_id = texte["id"]

    ajouter_noeud(
        node_id,
        "Texte",
        type=texte.get("type", ""),
        numero=str(texte.get("numero", "")),
        date=str(texte.get("date", "")),
        rang=int(texte.get("rang", 0)),
        jo=texte.get("jo") or "",
        titre=texte.get("titre") or "",
        lien_source=texte.get("lien_source") or ""
    )


# --------------------------------------------------
# 4. NOEUDS NOTION
# --------------------------------------------------

for code, libelle in NOTIONS.items():
    notion_id = f"notion:{code}"

    ajouter_noeud(
        notion_id,
        "Notion",
        libelle_fr=libelle
    )


# --------------------------------------------------
# 5. CONSTRUIRE LES ARTICLES ET LEURS VERSIONS
# --------------------------------------------------

def traiter_article(enregistrement, texte_id=None, id_explicite=None):
    numero = enregistrement.get("numero")

    if id_explicite:
        article_id = id_explicite
        texte_id = parent_article(article_id)
    else:
        texte_nom = enregistrement.get("texte")
        article_id = creer_id_article(texte_nom, numero)

        if not article_id:
            return

        texte_id = parent_article(article_id)

    if not G.has_node(texte_id):
        warnings.append(
            f"Texte parent absent pour {article_id}: {texte_id}"
        )
        return

    # Article : une seule identité par numéro
    edition = str(enregistrement.get("version") or "").strip()

    if G.has_node(article_id):
        ancienne_edition = G.nodes[article_id].get("_edition_max", "")
    else:
        ancienne_edition = ""

    statut = enregistrement.get("statut") or "en vigueur"

    # On conserve les attributs de la version la plus récente
    if not G.has_node(article_id):
        ajouter_noeud(
            article_id,
            "Article",
            texte=texte_id,
            numero=str(numero).strip(),
            statut=statut,
            titre=enregistrement.get("titre") or "",
            chapitre=enregistrement.get("chapitre") or "",
            _edition_max=edition
        )
    elif edition.isdigit() and (
        not ancienne_edition.isdigit()
        or int(edition) >= int(ancienne_edition)
    ):
        G.nodes[article_id].update({
            "statut": statut,
            "titre": enregistrement.get("titre") or "",
            "chapitre": enregistrement.get("chapitre") or "",
            "_edition_max": edition
        })

    # Relation Texte -> Article
    # Relation Texte -> Article : une seule fois par article
    relations_existantes = G.get_edge_data(
        texte_id,
        article_id,
        default={}
    )

    deja_lie = any(
        attrs.get("relation") == "contient"
        for attrs in relations_existantes.values()
    )

    if not deja_lie:
        ajouter_relation(texte_id, article_id, "contient")

    # Version
    langue = str(enregistrement.get("langue") or "").lower()

    if not edition_valide(edition) or langue not in ("fr", "ar"):
        warnings.append(
            f"Version ignorée (édition/langue invalide) : {article_id}"
        )
        return

    version_id = f"{article_id}/v:{edition}/{langue}"

    version_attrs = {
        "article": article_id,
        "langue": langue,
        "edition": edition,
        "contenu": enregistrement.get("contenu") or "",
        "relu": bool(enregistrement.get("relu", False))
    }

    if enregistrement.get("source"):
        version_attrs["source"] = str(enregistrement["source"])

    if not G.has_node(version_id):
        ajouter_noeud(
            version_id,
            "Version",
            **version_attrs
        )
    else:
        # Ne pas écraser un contenu existant sans signaler le conflit
        ancien = G.nodes[version_id].get("contenu", "")
        nouveau = version_attrs["contenu"]

        if ancien and nouveau and ancien != nouveau:
            warnings.append(
                f"Contenus différents pour la même version : {version_id}"
            )

    ajouter_relation(article_id, version_id, "a_version")


# Articles de la loi 90-11 et loi 22-16
for article in ARTICLES:
    traiter_article(article)


# Articles de sources complémentaires
for article in ARTICLES_SOURCES:
    traiter_article(
        article,
        id_explicite=article.get("id")
    )


# Articles de la Constitution
for article in CONSTITUTION:
    traiter_article(article)


# Articles de l'ordonnance 96-21 (arabe)
for article in ORDONNANCE_96:
    traiter_article(article)


# --------------------------------------------------
# 6. RELATIONS JURIDIQUES
# --------------------------------------------------

for relation in RELATIONS:
    source = relation.get("source")
    cible = relation.get("cible")
    type_relation = relation.get("relation")

    if not source or not cible or not type_relation:
        warnings.append("Relation juridique incomplète")
        continue

    attrs = {}

    if relation.get("date"):
        attrs["date"] = str(relation["date"])

    if relation.get("jo"):
        attrs["jo"] = str(relation["jo"])

    ajouter_relation(
        source,
        cible,
        type_relation,
        **attrs
    )


# --------------------------------------------------
# 7. RELATIONS EXTRAITES : renvoie_a / concerne
# --------------------------------------------------

for relation in RELATIONS_ENTITES:
    source = relation.get("source")
    cible = relation.get("cible")
    type_relation = relation.get("relation")

    if not source or not cible or not type_relation:
        warnings.append("Relation d'entité incomplète")
        continue

    ajouter_relation(
        source,
        cible,
        type_relation
    )


# --------------------------------------------------
# 8. NETTOYAGE DES ATTRIBUTS INTERNES
# --------------------------------------------------

for _, attrs in G.nodes(data=True):
    attrs.pop("_edition_max", None)


# --------------------------------------------------
# 9. EXPORT JSON
# --------------------------------------------------

nodes_json = []

for node_id, attrs in G.nodes(data=True):
    nodes_json.append({
        "id": node_id,
        **dict(attrs)
    })

edges_json = []

for source, cible, key, attrs in G.edges(keys=True, data=True):
    edges_json.append({
        "source": source,
        "cible": cible,
        "key": str(key),
        **dict(attrs)
    })

resultat = {
    "ontologie_version": ONTO.get("version"),
    "statistiques": {
        "noeuds": G.number_of_nodes(),
        "relations": G.number_of_edges(),
        "classes": dict(Counter(
            attrs.get("classe")
            for _, attrs in G.nodes(data=True)
        )),
        "types_relations": dict(Counter(
            attrs.get("relation")
            for _, _, attrs in G.edges(data=True)
        ))
    },
    "noeuds": nodes_json,
    "relations": edges_json
}

json_path = GRAPH_DIR / "graphe.json"

with json_path.open("w", encoding="utf-8") as f:
    json.dump(resultat, f, ensure_ascii=False, indent=2)


# --------------------------------------------------
# 10. EXPORT GRAPHML
# --------------------------------------------------

# GraphML accepte les attributs simples uniquement.
# On convertit les valeurs en chaînes pour garantir l'export.

G_GRAPHML = nx.MultiDiGraph()

for node_id, attrs in G.nodes(data=True):
    clean_attrs = {
        key: (
            value if isinstance(value, (str, int, float, bool))
            else json.dumps(value, ensure_ascii=False)
        )
        for key, value in attrs.items()
        if value is not None
    }

    G_GRAPHML.add_node(node_id, **clean_attrs)

for source, cible, key, attrs in G.edges(keys=True, data=True):
    clean_attrs = {
        attr_key: (
            value if isinstance(value, (str, int, float, bool))
            else json.dumps(value, ensure_ascii=False)
        )
        for attr_key, value in attrs.items()
        if value is not None
    }

    G_GRAPHML.add_edge(
        source,
        cible,
        key=str(key),
        **clean_attrs
    )

graphml_path = GRAPH_DIR / "graphe.graphml"
nx.write_graphml(G_GRAPHML, graphml_path)


# --------------------------------------------------
# 11. RAPPORT
# --------------------------------------------------

print("\n========== GRAPHE JURIDEAZOR ==========")
print("Noeuds :", G.number_of_nodes())
print("Relations :", G.number_of_edges())

print("\nClasses :")
for classe, nombre in Counter(
    attrs.get("classe") for _, attrs in G.nodes(data=True)
).items():
    print(f"  {classe}: {nombre}")

print("\nTypes de relations :")
for relation, nombre in Counter(
    attrs.get("relation") for _, _, attrs in G.edges(data=True)
).items():
    print(f"  {relation}: {nombre}")

print("\nFichiers générés :")
print(" ", json_path)
print(" ", graphml_path)

print("\nAvertissements :", len(warnings))
for warning in warnings[:30]:
    print(" -", warning)

if len(warnings) > 30:
    print(f" ... et {len(warnings) - 30} autres avertissements")

print("\n=======================================")
