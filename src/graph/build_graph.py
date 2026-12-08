
from __future__ import annotations

import json
import re
from pathlib import Path
from collections import Counter
from xml.sax.saxutils import escape

import networkx as nx


# --------------------------------------------------
# 1. CHEMINS ET CHARGEMENT DES DONNEES
# --------------------------------------------------

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "processed"
GRAPH_DIR = ROOT / "data" / "graph"

GRAPH_DIR.mkdir(parents=True, exist_ok=True)


def lire_json(path: Path):
    with path.open("r", encoding="utf-8-sig") as f:
        return json.load(f)


ONTO = lire_json(GRAPH_DIR / "ontologie.json")

TEXTES = lire_json(DATA / "textes.json")
ARTICLES = lire_json(DATA / "articles.json")
ARTICLES_SOURCES = lire_json(DATA / "articles_sources.json")
CONSTITUTION = lire_json(DATA / "constitution.json")
ORDONNANCE_96 = lire_json(DATA / "ordonnance_96_21_ar.json")
RELATIONS = lire_json(DATA / "relations.json")
RELATIONS_ENTITES = lire_json(DATA / "relations_entites.json")
VERSIONS = lire_json(DATA / "versions.json")

MAPPING_TEXTES = ONTO["textes_articles"]
NOTIONS = ONTO["notions"]

G = nx.MultiDiGraph()
warnings = []


# --------------------------------------------------
# 2. FONCTIONS UTILITAIRES
# --------------------------------------------------

def ajouter_noeud(node_id, classe, **attrs):
    """Ajoute un noeud sans ecraser un noeud deja existant."""

    if G.has_node(node_id):
        if G.nodes[node_id].get("classe") != classe:
            warnings.append(
                f"Classe differente pour le noeud {node_id}"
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
        warnings.append(f"Texte non mappe : {texte}")
        return None

    if numero is None:
        return None

    return f"{texte_id}/art:{str(numero).strip()}"


# --------------------------------------------------
# 2.1. LECTURE DES DIVERGENCES ARABE / FRANCAIS
# --------------------------------------------------

ECARTS_PATH = ROOT / "docs" / "ecarts_ar_fr.md"


def nettoyer_cellule_markdown(texte):
    """Nettoie une cellule d'un tableau Markdown."""

    texte = texte.strip()

    texte = re.sub(r"<br\s*/?>", " ", texte, flags=re.IGNORECASE)
    texte = re.sub(r"\*\*(.*?)\*\*", r"\1", texte)
    texte = re.sub(r"\*(.*?)\*", r"\1", texte)
    texte = texte.replace("`", "")

    texte = re.sub(r"\s+", " ", texte).strip()

    return texte


def lire_divergences_ar_fr():
    """
    Lit les divergences depuis docs/ecarts_ar_fr.md.
    Les numeros et descriptions sont lus depuis le tableau Markdown.
    """

    if not ECARTS_PATH.exists():
        warnings.append(
            f"Fichier des divergences introuvable : {ECARTS_PATH}"
        )
        return {}

    contenu = ECARTS_PATH.read_text(encoding="utf-8")

    divergences = {}

    index_article = None
    index_lecture = None

    for ligne in contenu.splitlines():

        ligne = ligne.strip()

        if not ligne.startswith("|"):
            continue

        cellules = [
            cellule.strip()
            for cellule in ligne.strip("|").split("|")
        ]

        if index_article is None:

            entetes = [
                nettoyer_cellule_markdown(cellule).lower()
                for cellule in cellules
            ]

            if "art." in entetes and "lecture" in entetes:
                index_article = entetes.index("art.")
                index_lecture = entetes.index("lecture")

            continue

        if all(
            re.fullmatch(
                r":?-{3,}:?",
                cellule.replace(" ", "")
            )
            for cellule in cellules
        ):
            continue

        if len(cellules) <= max(index_article, index_lecture):
            continue

        numero = nettoyer_cellule_markdown(
            cellules[index_article]
        )

        description = nettoyer_cellule_markdown(
            cellules[index_lecture]
        )

        if not numero or not description:
            continue

        if not re.fullmatch(
            r"\d+(?:\s+(?:bis|ter|quater)(?:\s+\d+)?)?",
            numero,
            flags=re.IGNORECASE
        ):
            continue

        divergences[numero] = description

    if index_article is None:
        warnings.append(
            "Tableau des divergences introuvable "
            "ou colonnes Art. / Lecture absentes"
        )

    return divergences


def ajouter_divergences_ar_fr():
    """
    Ajoute divergence_ar_fr aux noeuds Article concernes.
    """

    divergences = lire_divergences_ar_fr()

    nombre_ajoute = 0

    for numero, description in divergences.items():

        article_id = creer_id_article("Loi 90-11", numero)

        if not article_id:
            continue

        if not G.has_node(article_id):
            warnings.append(
                f"Article absent pour la divergence AR/FR : {article_id}"
            )
            continue

        if G.nodes[article_id].get("classe") != "Article":
            warnings.append(
                f"Le noeud n'est pas un Article : {article_id}"
            )
            continue

        G.nodes[article_id]["divergence_ar_fr"] = description
        nombre_ajoute += 1

    return nombre_ajoute


def edition_valide(edition):
    return bool(re.fullmatch(r"\d{4}", str(edition)))


def relation_contient_existe(texte_id, article_id):
    relations = G.get_edge_data(
        texte_id,
        article_id,
        default={}
    )

    return any(
        attrs.get("relation") == "contient"
        for attrs in relations.values()
    )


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
# 5. CONSTRUIRE LES ARTICLES ET LEURS ANCIENNES VERSIONS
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

    edition = str(
        enregistrement.get("version") or ""
    ).strip()

    if G.has_node(article_id):
        ancienne_edition = G.nodes[article_id].get(
            "_edition_max", ""
        )
    else:
        ancienne_edition = ""

    statut = enregistrement.get("statut") or "en vigueur"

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

    if not relation_contient_existe(texte_id, article_id):
        ajouter_relation(
            texte_id,
            article_id,
            "contient"
        )

    langue = str(
        enregistrement.get("langue") or ""
    ).lower()

    if not edition_valide(edition) or langue not in ("fr", "ar"):

        warnings.append(
            f"Version ignoree (edition/langue invalide) : {article_id}"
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
        version_attrs["source"] = str(
            enregistrement["source"]
        )

    if not G.has_node(version_id):

        ajouter_noeud(
            version_id,
            "Version",
            **version_attrs
        )

    else:
        ancien = G.nodes[version_id].get("contenu", "")
        nouveau = version_attrs["contenu"]

        if ancien and nouveau and ancien != nouveau:
            warnings.append(
                f"Contenus differents pour la meme version : {version_id}"
            )

    ajouter_relation(
        article_id,
        version_id,
        "a_version"
    )


# --------------------------------------------------
# 6. ARTICLES EXISTANTS
# --------------------------------------------------

for article in ARTICLES:
    traiter_article(article)


for article in ARTICLES_SOURCES:
    traiter_article(
        article,
        id_explicite=article.get("id")
    )


for article in CONSTITUTION:
    traiter_article(article)


for article in ORDONNANCE_96:
    traiter_article(article)


# --------------------------------------------------
# 6.1. DIVERGENCES ARABE / FRANCAIS
# --------------------------------------------------

nombre_divergences = ajouter_divergences_ar_fr()

print(
    "\nArticles avec divergence AR/FR :",
    nombre_divergences
)


# --------------------------------------------------
# 7. NOUVELLES VERSIONS TEMPORELLES
# --------------------------------------------------

def traiter_version_temporelle(enregistrement):

    article_id = str(
        enregistrement.get("article") or ""
    ).strip()

    langue = str(
        enregistrement.get("langue") or ""
    ).lower().strip()

    date_debut = str(
        enregistrement.get("date_debut") or ""
    ).strip()

    if not article_id or "/art:" not in article_id:
        warnings.append(
            f"Identifiant Article invalide : {article_id}"
        )
        return

    if langue not in ("fr", "ar"):
        warnings.append(
            f"Langue invalide pour {article_id} : {langue}"
        )
        return

    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date_debut):
        warnings.append(
            f"Date de debut invalide pour {article_id} : {date_debut}"
        )
        return

    texte_id = parent_article(article_id)

    if not G.has_node(texte_id):
        warnings.append(
            f"Texte parent absent pour la version temporelle : {texte_id}"
        )
        return

    if not G.has_node(article_id):
        warnings.append(
            f"Article absent pour la version temporelle : {article_id}"
        )
        return

    if not relation_contient_existe(texte_id, article_id):
        ajouter_relation(
            texte_id,
            article_id,
            "contient"
        )

    version_id = f"{article_id}/v:{date_debut}/{langue}"

    version_attrs = {
        "article": article_id,
        "langue": langue,
        "date_debut": date_debut,
        "date_fin": enregistrement.get("date_fin") or "",
        "date_texte": enregistrement.get("date_texte") or "",
        "texte_source": enregistrement.get("texte_source") or "",
        "jo": enregistrement.get("jo") or "",
        "page": str(enregistrement.get("page") or ""),
        "statut": enregistrement.get("statut") or "",
        "contenu": enregistrement.get("contenu") or "",
        "origine": "versions.json"
    }

    if not G.has_node(version_id):

        ajouter_noeud(
            version_id,
            "Version",
            **version_attrs
        )

    else:
        ancien = G.nodes[version_id].get("contenu", "")
        nouveau = version_attrs["contenu"]

        if ancien and nouveau and ancien != nouveau:
            warnings.append(
                f"Conflit de contenu pour la version temporelle : {version_id}"
            )

    ajouter_relation(
        article_id,
        version_id,
        "a_version"
    )


for version in VERSIONS:
    traiter_version_temporelle(version)


# --------------------------------------------------
# 8. RELATIONS JURIDIQUES
# --------------------------------------------------

for relation in RELATIONS:

    source = relation.get("source")
    cible = relation.get("cible")
    type_relation = relation.get("relation")

    if not source or not cible or not type_relation:
        warnings.append("Relation juridique incomplete")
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
# 9. RELATIONS EXTRAITES : renvoie_a / concerne
# --------------------------------------------------

for relation in RELATIONS_ENTITES:

    source = relation.get("source")
    cible = relation.get("cible")
    type_relation = relation.get("relation")

    if not source or not cible or not type_relation:
        warnings.append("Relation d'entite incomplete")
        continue

    ajouter_relation(
        source,
        cible,
        type_relation
    )


# --------------------------------------------------
# 10. NETTOYAGE DES ATTRIBUTS INTERNES
# --------------------------------------------------

for _, attrs in G.nodes(data=True):
    attrs.pop("_edition_max", None)


# --------------------------------------------------
# 11. EXPORT JSON
# --------------------------------------------------

nodes_json = []

for node_id, attrs in G.nodes(data=True):

    nodes_json.append({
        "id": node_id,
        **dict(attrs)
    })


edges_json = []

for source, cible, key, attrs in G.edges(
    keys=True,
    data=True
):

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

        "articles_avec_divergence_ar_fr": sum(
            1
            for _, attrs in G.nodes(data=True)
            if (
                attrs.get("classe") == "Article"
                and attrs.get("divergence_ar_fr")
            )
        ),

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

    json.dump(
        resultat,
        f,
        ensure_ascii=False,
        indent=2
    )


# --------------------------------------------------
# 12. EXPORT GRAPHML
# --------------------------------------------------

G_GRAPHML = nx.MultiDiGraph()

# Conserver les divergences pour les ajouter manuellement.
# Cela evite de renumeroter les anciennes cles GraphML.
divergences_graphml = {}

for node_id, attrs in G.nodes(data=True):

    if attrs.get("divergence_ar_fr"):
        divergences_graphml[node_id] = str(
            attrs["divergence_ar_fr"]
        )

    clean_attrs = {
        key: (
            value
            if isinstance(value, (str, int, float, bool))
            else json.dumps(value, ensure_ascii=False)
        )
        for key, value in attrs.items()
        if value is not None and key != "divergence_ar_fr"
    }

    G_GRAPHML.add_node(
        node_id,
        **clean_attrs
    )


for source, cible, key, attrs in G.edges(
    keys=True,
    data=True
):

    clean_attrs = {
        attr_key: (
            value
            if isinstance(value, (str, int, float, bool))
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

# Exporter les attributs existants sans divergence_ar_fr.
nx.write_graphml(
    G_GRAPHML,
    graphml_path
)


# Ajouter la nouvelle propriete avec la cle d27.
if divergences_graphml:

    texte_xml = graphml_path.read_text(encoding="utf-8")

    if 'attr.name="divergence_ar_fr"' in texte_xml:
        raise ValueError(
            "La propriete divergence_ar_fr existe deja dans GraphML."
        )

    declaration = (
        '  <key id="d27" for="node" '
        'attr.name="divergence_ar_fr" attr.type="string" />\n'
    )

    texte_xml, nb = re.subn(
        r'(?=  <graph\b)',
        declaration,
        texte_xml,
        count=1
    )

    if nb != 1:
        raise ValueError(
            "Impossible d'ajouter la declaration de la cle d27."
        )

    for node_id, description in divergences_graphml.items():

        pattern = re.compile(
            r'(<node id="' + re.escape(node_id) + r'">.*?)'
            r'(\s*</node>)',
            re.DOTALL
        )

        texte_xml, nb = pattern.subn(
            lambda match: (
                match.group(1)
                + '\n      <data key="d27">'
                + escape(description)
                + '</data>'
                + match.group(2)
            ),
            texte_xml,
            count=1
        )

        if nb != 1:
            raise ValueError(
                f"Noeud GraphML introuvable : {node_id}"
            )

    graphml_path.write_text(
        texte_xml,
        encoding="utf-8"
    )


# --------------------------------------------------
# 13. RAPPORT
# --------------------------------------------------

print("\n========== GRAPHE JURIDEAZOR ==========")

print("Noeuds :", G.number_of_nodes())
print("Relations :", G.number_of_edges())


print("\nClasses :")

for classe, nombre in Counter(
    attrs.get("classe")
    for _, attrs in G.nodes(data=True)
).items():

    print(f"  {classe}: {nombre}")


print("\nTypes de relations :")

for relation, nombre in Counter(
    attrs.get("relation")
    for _, _, attrs in G.edges(data=True)
).items():

    print(f"  {relation}: {nombre}")


versions_temporelles = [
    (node_id, attrs)
    for node_id, attrs in G.nodes(data=True)
    if (
        attrs.get("classe") == "Version"
        and attrs.get("origine") == "versions.json"
    )
]

print(
    "\nVersions temporelles ajoutees :",
    len(versions_temporelles)
)


print("\nFichiers generes :")
print(" ", json_path)
print(" ", graphml_path)


print("\nAvertissements :", len(warnings))

for warning in warnings[:30]:
    print(" -", warning)

if len(warnings) > 30:
    print(
        f" ... et {len(warnings) - 30} autres avertissements"
    )


print("\n=======================================")
