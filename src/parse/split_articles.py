
import re
import json
from pathlib import Path
from collections import Counter


# File paths
INPUT = Path("data/processed/loi_90_11.txt")
INPUT_22_16 = Path("data/processed/loi_22_16.txt")
OUTPUT = Path("data/processed/articles.json")

# Read the law text
text = INPUT.read_text(encoding="utf-8")


# Match article numbers, including special articles
ARTICLE_RE = re.compile(
    r"\bArt\s*\.?\s*"
    r"(\d+(?:-\d+|\s+(?:bis|ter|quater)(?:\s+\d+)?)?)"
    r"\s*[-–—]",
    re.IGNORECASE
)


# Match chapter headings
CHAPTER_RE = re.compile(
    r"\bChapitre\s+([IVXLCDM]+)\s+",
    re.IGNORECASE
)


# Match uppercase title headings only
TITLE_RE = re.compile(
    r"(?im)^\s*#?\s*TITRE\s+([IVXLCDM]+)\s*(.*?)\s*$"
)

# Match structural headings
STRUCTURE_RE = re.compile(
    r"(?-i:\bTITRE\s+[IVXLCDM]+\b)|"
    r"\bChapitre\s+[IVXLCDM]+\b|"
    r"\bSection\s+\d+\b",
    re.IGNORECASE
)
ABROGATIONS = {
    "72": "Décret législatif 94-09",
    "22": "Ordonnance 97-03",
    "23": "Ordonnance 97-03",
    "24": "Ordonnance 97-03",
    "25": "Ordonnance 97-03",
    "26": "Ordonnance 97-03"
}

# Find all article headings
matches = list(ARTICLE_RE.finditer(text))

articles = []
current_chapter = None
current_title = None


# Process each article
for i, match in enumerate(matches):

    number = re.sub(r"\s+", " ", match.group(1)).strip()

    # Extract the text belonging to the current article
    end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
    block = text[match.end():end].strip()

    # Keep the chapter assigned before reading the current article
    article_chapter = current_chapter
    article_title = current_title

    # Detect chapter and title headings
    chapter_matches = list(CHAPTER_RE.finditer(block))
    title_matches = list(TITLE_RE.finditer(block))

    next_chapter = current_chapter
    next_title = current_title
    chapter_match = None

    if title_matches:
        last_title = title_matches[-1]

        roman_title = last_title.group(1)
        title_name = re.split(
            r"\bChapitre\s+[IVXLCDM]+\b",
            last_title.group(2),
            maxsplit=1,
            flags=re.IGNORECASE
        )[0].strip()

        next_title = f"TITRE {roman_title} - {title_name}"

        chapters_after_title = [
            chapter for chapter in chapter_matches
            if chapter.start() > last_title.start()
        ]

        if chapters_after_title:
            chapter_match = chapters_after_title[-1]
        else:
            next_chapter = None

    elif chapter_matches:
        chapter_match = chapter_matches[-1]

    # Extract the chapter name
    if chapter_match:
        roman_number = chapter_match.group(1)

        chapter_tail = block[chapter_match.end():]

        chapter_title = re.split(
            r"\b(?:Section\s+\d+|"
            r"TITRE\s+[IVXLCDM]+|"
            r"Chapitre\s+[IVXLCDM]+)\b",
            chapter_tail,
            maxsplit=1,
            flags=re.IGNORECASE
        )[0].strip(" \n\r:-")

        next_chapter = f"Chapitre {roman_number} - {chapter_title}"
    # Remove structural headings from article content
    structural_matches = list(STRUCTURE_RE.finditer(block))

    if structural_matches:
        content = block[:structural_matches[0].start()].strip()
    else:
        content = block.strip()
    # Determine the legal status of the article
    abrogation = ABROGATIONS.get(number)
    # Store article information
    articles.append({
        "texte": "Loi 90-11",
        "numero": number,
        "titre": article_title,
        "chapitre": article_chapter,
        "contenu": content,
        "version": "1997",
        "langue": "fr",
        "statut": "abrogé" if abrogation else "en vigueur",
        "abroge_par": abrogation
    })

    # Update the chapter for the next article
    current_chapter = next_chapter
    current_title = next_title

# Read the 7 articles added by Law 22-16
text_22_16 = INPUT_22_16.read_text(encoding="utf-8")

matches_22_16 = list(ARTICLE_RE.finditer(text_22_16))

new_articles = []

for i, match in enumerate(matches_22_16):
    number = re.sub(r"\s+", " ", match.group(1)).strip()

    end = (
        matches_22_16[i + 1].start()
        if i + 1 < len(matches_22_16)
        else len(text_22_16)
    )

    content = text_22_16[match.end():end].strip()

    new_articles.append({
        "texte": "Loi 22-16",
        "numero": number,
        "titre": None,
        "chapitre": None,
        "contenu": content,
        "version": "2022",
        "langue": "fr",
        "statut": "en vigueur",
        "abroge_par": None
    })

# Add the new articles to the original articles
articles.extend(new_articles)

# Check that exactly 7 articles were extracted
assert len(new_articles) == 7, (
    f"Expected 7 articles, found {len(new_articles)}"
)

print("Articles added from Law 22-16:", len(new_articles))

# Create the output directory if it does not exist
OUTPUT.parent.mkdir(parents=True, exist_ok=True)


# Save articles as JSON
with OUTPUT.open("w", encoding="utf-8") as f:
    json.dump(articles, f, ensure_ascii=False, indent=2)


# Validate extracted articles
numbers = [article["numero"] for article in articles]

counts = Counter(numbers)

duplicates = {
    number: count
    for number, count in counts.items()
    if count > 1
}

without_content = [
    article["numero"]
    for article in articles
    if not article["contenu"]
]

without_chapter = [
    article["numero"]
    for article in articles
    if not article["chapitre"]
]
without_title = [
    article["numero"]
    for article in articles
    if not article["titre"]
]


# Count articles by chapter
chapter_counts = Counter(
    article["chapitre"] for article in articles
)


# Display validation results
print("Articles extracted:", len(articles))
print("Unique articles:", len(set(numbers)))
print("Duplicates:", duplicates)
print("Articles without content:", without_content)
print("Articles without chapter:", without_chapter)
print("Articles without title:", without_title)

print("\nArticles by chapter:")
for chapter, count in chapter_counts.items():
    print(chapter, ":", count)


# Display the first 10 articles
print("\nFirst 10 articles:")
for article in articles[:10]:
    print(article["numero"], "=>", article["chapitre"])


# Check the JSON structure
print("\nFirst article:")
print(json.dumps(articles[0], ensure_ascii=False, indent=2))

print("\nOutput:", OUTPUT)

import json

with open("data/processed/articles.json", encoding="utf-8") as f:
    data = json.load(f)

required_fields = {
    "texte",
    "numero",
    "titre",
    "chapitre",
    "contenu",
    "version",
    "langue",
    "statut",
    "abroge_par"
}

invalid = [
    article["numero"]
    for article in data
    if set(article.keys()) != required_fields
]

print("Total records:", len(data))
print("Invalid records:", invalid)
print("Article 56 bis exists:",
      any(a["numero"].lower() == "56 bis" for a in data))
print("\nAbrogated articles:")

for article in data:
    if article["statut"] == "abrogé":
        print(article["numero"], "=>", article["abroge_par"])

print("\nStatus values:", set(a["statut"] for a in data))
print("Language values:", set(a["langue"] for a in data))
print("\nArticles 135 to 158 - Titles:")

for article in data:
    if article["numero"].isdigit() and 135 <= int(article["numero"]) <= 158:
        print(article["numero"], "=>", article["titre"])