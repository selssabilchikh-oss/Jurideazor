
import json
import re
import unicodedata
from pathlib import Path


# --------------------------------------------------
# 1. Chemins du projet
# --------------------------------------------------

ROOT = Path(__file__).resolve().parents[2]

ONTOLOGIE_FILE = ROOT / "data" / "graph" / "ontologie.json"
ARTICLES_FILE = ROOT / "data" / "processed" / "articles.json"

OUTPUT_FILE = ROOT / "data" / "processed" / "relations_entites.json"


# --------------------------------------------------
# 2. Lecture des fichiers JSON
# --------------------------------------------------

def lire_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


ontology = lire_json(ONTOLOGIE_FILE)
articles_data = lire_json(ARTICLES_FILE)

articles = (
    articles_data
    if isinstance(articles_data, list)
    else articles_data.get("articles", [])
)

textes_articles = ontology["textes_articles"]
notions = ontology["notions"]


# --------------------------------------------------
# 3. Normalisation du texte
# --------------------------------------------------

def normaliser(texte):
    texte = str(texte).casefold()
    texte = unicodedata.normalize("NFD", texte)

    texte = "".join(
        c for c in texte
        if unicodedata.category(c) != "Mn"
    )

    texte = re.sub(r"\s+", " ", texte)

    return texte.strip()


def normaliser_numero(numero):
    return normaliser(numero)


# --------------------------------------------------
# 4. Construction des identifiants des articles
# --------------------------------------------------

articles_fr = [
    a for a in articles
    if a.get("langue", "fr") == "fr"
]

articles_index = {}
articles_ids = set()
relations = []

for article in articles_fr:

    texte = article.get("texte")
    numero = article.get("numero")

    if not texte or numero is None:
        continue

    texte_id = textes_articles.get(texte)

    if not texte_id:
        print(f"Attention : texte non reconnu : {texte}")
        continue

    article_id = f"{texte_id}/art:{numero}"

    cle = (
        texte_id,
        normaliser_numero(numero)
    )

    articles_index[cle] = article_id
    articles_ids.add(article_id)


# --------------------------------------------------
# 5. Extraction des renvois entre articles
# --------------------------------------------------

pattern_renvoi = re.compile(
    r"\barticles?\s+"
    r"(?P<refs>"
    r"\d+(?:-\d+)?(?:\s+(?:bis|ter|quater)(?:\s+\d+)?)?"
    r"(?:\s*(?:,|et|ou)\s*"
    r"\d+(?:-\d+)?(?:\s+(?:bis|ter|quater)(?:\s+\d+)?)?"
    r"|"
    r"\s+à\s+\d+"
    r")*"
    r")",
    re.IGNORECASE
)


def extraire_numeros(refs):

    intervalle = re.fullmatch(
        r"\s*(\d+)\s+à\s+(\d+)\s*",
        refs,
        re.IGNORECASE
    )

    if intervalle:
        debut = int(intervalle.group(1))
        fin = int(intervalle.group(2))

        if debut <= fin and fin - debut <= 100:
            return [
                str(n)
                for n in range(debut, fin + 1)
            ]

        return []

    pattern_numero = re.compile(
        r"\d+(?:-\d+)?(?:\s+(?:bis|ter|quater)(?:\s+\d+)?)?",
        re.IGNORECASE
    )

    return [
        n.strip()
        for n in pattern_numero.findall(refs)
    ]


for article in articles_fr:

    texte = article.get("texte")
    numero_source = article.get("numero")
    contenu = article.get("contenu", "")

    if not texte or numero_source is None:
        continue

    texte_id = textes_articles.get(texte)

    if not texte_id:
        continue

    source_id = f"{texte_id}/art:{numero_source}"

    for match in pattern_renvoi.finditer(contenu):

        contexte_apres = contenu[
            match.end():match.end() + 100
        ]

        # Ignorer les références à une autre loi.
        reference_externe = re.match(
            r"\s*(?:de|du|d')\s*"
            r"(?:la\s+loi|l'ordonnance|la\s+constitution)"
            r"\s*(?:n[°ºo])",
            contexte_apres,
            re.IGNORECASE
        )

        if reference_externe:
            continue

        numeros = extraire_numeros(
            match.group("refs")
        )

        for numero_cible in numeros:

            cle = (
                texte_id,
                normaliser_numero(numero_cible)
            )

            cible_id = articles_index.get(cle)

            if not cible_id or cible_id == source_id:
                continue

            relations.append({
                "source": source_id,
                "relation": "renvoie_a",
                "cible": cible_id
            })


# --------------------------------------------------
# 6. Préparation des notions de l'ontologie
# --------------------------------------------------

def extraire_aliases(notions_data):

    resultat = {}

    for cle, valeur in notions_data.items():

        notion_id = (
            cle if cle.startswith("notion:")
            else f"notion:{cle}"
        )

        aliases = []

        if isinstance(valeur, str):
            aliases.extend(valeur.split(","))

        elif isinstance(valeur, dict):

            libelle = valeur.get("libelle_fr", "")
            aliases.append(libelle)

            synonymes = valeur.get(
                "synonymes",
                valeur.get("aliases", [])
            )

            if isinstance(synonymes, str):
                synonymes = synonymes.split(",")

            aliases.extend(synonymes)

        for alias in aliases:

            alias = normaliser(alias)

            if alias:
                resultat.setdefault(
                    notion_id, set()
                ).add(alias)

    return resultat


notions_aliases = extraire_aliases(notions)


# Trier les alias du plus long au plus court.
alias_tries = sorted(
    [
        (alias, notion_id)
        for notion_id, aliases in notions_aliases.items()
        for alias in aliases
    ],
    key=lambda x: len(x[0]),
    reverse=True
)


# --------------------------------------------------
# 7. Extraction des relations concerne
# --------------------------------------------------

for article in articles_fr:

    texte = article.get("texte")
    numero = article.get("numero")
    contenu = article.get("contenu", "")

    if not texte or numero is None:
        continue

    texte_id = textes_articles.get(texte)

    if not texte_id:
        continue

    source_id = f"{texte_id}/art:{numero}"
    contenu_normalise = normaliser(contenu)

    for alias, notion_id in alias_tries:

        pattern = (
            r"(?<!\w)"
            + re.escape(alias)
            + r"(?!\w)"
        )

        if re.search(pattern, contenu_normalise):

            relations.append({
                "source": source_id,
                "relation": "concerne",
                "cible": notion_id
            })


# --------------------------------------------------
# 8. Suppression des doublons
# --------------------------------------------------

relations_uniques = []
relations_vues = set()

for relation in relations:

    cle = (
        relation["source"],
        relation["relation"],
        relation["cible"]
    )

    if cle not in relations_vues:

        relations_vues.add(cle)
        relations_uniques.append(relation)


# --------------------------------------------------
# 9. Export des relations extraites
# --------------------------------------------------

OUTPUT_FILE.parent.mkdir(
    parents=True,
    exist_ok=True
)

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:

    json.dump(
        relations_uniques,
        f,
        ensure_ascii=False,
        indent=2
    )


# --------------------------------------------------
# 10. Résumé de l'extraction
# --------------------------------------------------

nb_renvois = sum(
    r["relation"] == "renvoie_a"
    for r in relations_uniques
)

nb_concerne = sum(
    r["relation"] == "concerne"
    for r in relations_uniques
)

print("\n===== EXTRACTION TERMINEE =====")
print(f"Articles français traités : {len(articles_fr)}")
print(f"Articles identifiés : {len(articles_ids)}")
print(f"Relations renvoie_a : {nb_renvois}")
print(f"Relations concerne : {nb_concerne}")
print(f"Total des relations : {len(relations_uniques)}")
print(f"Fichier créé : {OUTPUT_FILE}")
