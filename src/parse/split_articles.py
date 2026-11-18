
import re
import json
from pathlib import Path
from collections import Counter


# File paths
INPUT = Path("data/processed/loi_90_11.txt")
OUTPUT = Path("data/processed/articles.json")


# Read the law text
text = INPUT.read_text(encoding="utf-8")


# Match article numbers, including special articles
ARTICLE_RE = re.compile(
    r"\bArt\s*\.?\s*"
    r"(\d+(?:-\d+|\s+(?:bis|ter|quater))?)"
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
    r"\bTITRE\s+[IVXLCDM]+\b"
)

# Match structural headings
STRUCTURE_RE = re.compile(
    r"(?-i:\bTITRE\s+[IVXLCDM]+\b)|"
    r"\bChapitre\s+[IVXLCDM]+\b|"
    r"\bSection\s+\d+\b",
    re.IGNORECASE
)


# Find all article headings
matches = list(ARTICLE_RE.finditer(text))

articles = []
current_chapter = None


# Process each article
for i, match in enumerate(matches):

    number = re.sub(r"\s+", " ", match.group(1)).strip()

    # Extract the text belonging to the current article
    end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
    block = text[match.end():end].strip()

    # Keep the chapter assigned before reading the current article
    article_chapter = current_chapter

    # Detect chapter and title headings
    chapter_matches = list(CHAPTER_RE.finditer(block))
    title_matches = list(TITLE_RE.finditer(block))

    next_chapter = current_chapter
    chapter_match = None

    if title_matches:
        # Check whether a chapter heading appears after the last title
        last_title = title_matches[-1]

        chapters_after_title = [
            chapter for chapter in chapter_matches
            if chapter.start() > last_title.start()
        ]

        if chapters_after_title:
            chapter_match = chapters_after_title[-1]
        else:
            # Reset the chapter when a new title has no chapter heading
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

    # Store article information
    articles.append({
        "texte": "Loi 90-11",
        "numero": number,
        "chapitre": article_chapter,
        "contenu": content,
        "version": "texte_actuel"
    })

    # Update the chapter for the next article
    current_chapter = next_chapter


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
    "chapitre",
    "contenu",
    "version"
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