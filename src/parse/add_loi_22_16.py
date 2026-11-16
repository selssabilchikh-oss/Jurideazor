import json
import re
import ftfy
import pymupdf

PDF = "data/raw/F2022049.pdf"
LOI_90_11 = "data/processed/loi_90_11.txt"
OUT_22_16 = "data/processed/loi_22_16.txt"
OUT_JSON = "data/processed/ajouts_22_16.json"

# 1. Read pages 10-11 of JO n° 49 and keep only law 22-16
doc = pymupdf.open(PDF)
lines = []
for p in (9, 10):                       # pages 10 and 11 (0-based index)
    lines += doc[p].get_text().splitlines()

HEADER_LINES = {"21 Dhou El Hidja 1443", "20 juillet 2022"}

def is_header(line):
    l = line.strip()
    return (not l or bool(re.fullmatch(r"\d{1,2}", l)) or l in HEADER_LINES
            or l.startswith("JOURNAL OFFICIEL DE LA REPUBLIQUE"))

text = " ".join(l.strip() for l in lines if not is_header(l))
text = re.sub(r"\s+", " ", ftfy.fix_text(text))
text = text.replace("sacarrière", "sa carrière")
text = text.replace("avantl'", "avant l'")
text = text.replace("avantl’", "avant l’")
text = re.sub(r"([,;:])(?=[A-Za-zÀ-ÿ])", r"\1 ", text)

start = text.index("Loi n° 22-16 du 21 Dhou El Hidja 1443")
end = text.index("Abdelmadjid TEBBOUNE.", start) + len("Abdelmadjid TEBBOUNE.")
law = re.sub(r"\s+", " ", re.sub(r"—{2,}", " ", text[start:end]))

# 2. Split law 22-16 into its own 5 articles
parts = re.split(r"(Article 1er|Art\. [2-5])\. — ", law)
preamble = parts[0].strip()
own = []
for i in range(1, len(parts), 2):
    num = "1" if parts[i] == "Article 1er" else parts[i].split()[1]
    own.append((num, parts[i + 1].strip()))
print("Articles of law 22-16:", [n for n, _ in own])

with open(OUT_22_16, "w", encoding="utf-8") as f:
    f.write(f"# {preamble}\n\n")
    f.write("\n\n".join(f"Art. {n} - {c}" for n, c in own) + "\n")

# 3. Extract the 7 new articles quoted inside art. 2
art2 = dict(own)["2"]
pieces = re.split(r"«\s*Art\.\s+(56 bis(?: \d)?)\.\s*—\s*", art2)
new_articles = []
for i in range(1, len(pieces), 2):
    content = re.sub(r"\s*»\s*\.?\s*$", "", pieces[i + 1]).strip()
    if not content.endswith("."):
        content += "."
    new_articles.append((pieces[i], content))

expected = ["56 bis"] + [f"56 bis {i}" for i in range(1, 7)]
assert [n for n, _ in new_articles] == expected, [n for n, _ in new_articles]

# 4. Insert them in loi_90_11.txt right after Art. 56 (before the Chapitre V heading)
blocks = open(LOI_90_11, encoding="utf-8").read().strip().split("\n\n")
blocks = [b for b in blocks if not b.startswith("Art. 56 bis")]   # makes the script re-runnable
idx = next(i for i, b in enumerate(blocks) if b.startswith("Art. 56 - "))
blocks[idx + 1:idx + 1] = [f"Art. {n} - {c}" for n, c in new_articles]
with open(LOI_90_11, "w", encoding="utf-8") as f:
    f.write("\n\n".join(blocks) + "\n")

# 5. Metadata for the versioning step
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
with open(OUT_JSON, "w", encoding="utf-8") as f:
    json.dump(meta, f, ensure_ascii=False, indent=2)

# 6. Verification
final = open(LOI_90_11, encoding="utf-8").read()
ids = re.findall(r"(?m)^Art\. (\d+(?:-\d+)?(?: (?:bis|ter|quater)(?: \d)?)?) - ", final)
i = ids.index("56")
print("Articles in loi_90_11.txt:", len(ids), "(expected 179)")
print("Duplicates:", sorted({n for n in ids if ids.count(n) > 1}))
print("Around 56:", ids[i:i + 9])
for n, c in new_articles:
    print(f"Art. {n} - {c[:70]}...")