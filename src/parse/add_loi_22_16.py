
import json
import re
import ftfy
import pymupdf

PDF = "data/raw/F2022049.pdf"
OUT_ARTICLES = "data/processed/loi_22_16.txt"
OUT_FULL = "data/processed/loi_22_16_integral.txt"
OUT_JSON = "data/processed/ajouts_22_16.json"

HEADER = "# Loi n° 22-16, JO n° 49/2022"


# Clean spacing without changing legal punctuation
def clean_spacing(text):
    text = ftfy.fix_text(text)
    text = re.sub(r"\s+", " ", text).strip()

    # Missing spaces after punctuation
    text = re.sub(r"([,;:])(?=[A-Za-zÀ-ÿ])", r"\1 ", text)

    # Known missing spaces
    replacements = {
        "sacarrière": "sa carrière",
        "avantl'": "avant l'",
        "avantl’": "avant l’",
        "entreprise,conformément": "entreprise, conformément",
    }

    for old, new in replacements.items():
        text = text.replace(old, new)

    return text


# 1. Read pages 10-11 of JO n° 49
doc = pymupdf.open(PDF)

lines = []
for page_number in (9, 10):
    lines.extend(doc[page_number].get_text().splitlines())

doc.close()

HEADER_LINES = {
    "21 Dhou El Hidja 1443",
    "20 juillet 2022",
}


def is_header(line):
    line = line.strip()

    return (
        not line
        or bool(re.fullmatch(r"\d{1,2}", line))
        or line in HEADER_LINES
        or line.startswith("JOURNAL OFFICIEL DE LA REPUBLIQUE")
    )


text = " ".join(
    line.strip()
    for line in lines
    if not is_header(line)
)

text = clean_spacing(text)


# 2. Extract law 22-16
start_marker = "Loi n° 22-16 du 21 Dhou El Hidja 1443"
end_marker = "Abdelmadjid TEBBOUNE."

start = text.index(start_marker)
end = text.index(end_marker, start) + len(end_marker)

law = text[start:end]
law = re.sub(r"—{2,}", " ", law)
law = clean_spacing(law)


# 3. Split the law into its 5 original articles
parts = re.split(
    r"(Article 1er|Art\. [2-5])\. — ",
    law
)

preamble = parts[0].strip()
own = []

for i in range(1, len(parts), 2):
    number = (
        "1"
        if parts[i] == "Article 1er"
        else parts[i].split()[1]
    )

    content = clean_spacing(parts[i + 1])
    own.append((number, content))

print("Articles of law 22-16:", [n for n, _ in own])

assert [n for n, _ in own] == ["1", "2", "3", "4", "5"]


# 4. Save the complete text of law 22-16
with open(OUT_FULL, "w", encoding="utf-8") as file:
    file.write(f"# {preamble}\n\n")

    file.write(
        "\n\n".join(
            f"Art. {number} - {content}"
            for number, content in own
        )
        + "\n"
    )


# 5. Extract the 7 new articles from Article 2
article_2 = dict(own)["2"]

pieces = re.split(
    r"«\s*Art\.\s+(56 bis(?: \d)?)\.\s*—\s*",
    article_2
)

new_articles = []

for i in range(1, len(pieces), 2):
    content = re.sub(
        r"\s*»\s*\.?\s*$",
        "",
        pieces[i + 1]
    ).strip()

    content = clean_spacing(content)

    if not content.endswith("."):
        content += "."

    new_articles.append((pieces[i], content))


expected = ["56 bis"] + [
    f"56 bis {i}" for i in range(1, 7)
]

assert [n for n, _ in new_articles] == expected, [
    n for n, _ in new_articles
]


# 6. Save the 7 articles in a separate file
# loi_90_11.txt is NOT modified by this script

with open(OUT_ARTICLES, "w", encoding="utf-8") as file:
    file.write(HEADER + "\n\n")

    file.write(
        "\n\n".join(
            f"Art. {number} - {content}"
            for number, content in new_articles
        )
        + "\n"
    )


# 7. Save metadata
meta = {
    "texte": "Loi n° 22-16 du 20 juillet 2022 complétant la loi n° 90-11",
    "jo": "JORA n° 49 du 20 juillet 2022",
    "source": "https://www.joradp.dz/FTP/jo-francais/2022/F2022049.pdf",
    "date_publication": "2022-07-20",
    "articles_ajoutes": [n for n, _ in new_articles],
    "article_complete": {
        "article": "64",
        "ajout": "dernier tiret : du congé pour création d'entreprise",
    },
}

with open(OUT_JSON, "w", encoding="utf-8") as file:
    json.dump(meta, file, ensure_ascii=False, indent=2)


# 8. Verification
with open(
    "data/processed/loi_90_11.txt",
    encoding="utf-8"
) as file:
    original_text = file.read()

ids = re.findall(
    r"(?m)^Art\. (\d+(?:-\d+)?(?: (?:bis|ter|quater))?) - ",
    original_text
)

print("\n--- VERIFICATION ---")
print("loi_90_11.txt:", len(ids), "units (expected 172)")
print(
    "56 bis still in loi_90_11.txt:",
    any(n.startswith("56 bis") for n in ids)
)
print("loi_22_16.txt:", len(new_articles), "articles (expected 7)")

for number, content in new_articles:
    print(
        f"Art. {number} ends with: ...{content[-60:]}"
    )

print("\nFiles generated successfully.")
