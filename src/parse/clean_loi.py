import re
import ftfy

RAW = "data/raw/loi_90_11_wipo_original.txt"
OUT = "data/processed/loi_90_11.txt"

text = ftfy.fix_text(open(RAW, encoding="utf-8").read())

# 1. Keep only the law itself (drop the Constitution preamble and the signature)
start = re.search(r"Article\s+(?:ler|1er)\s*[-–—]", text).start()
end = text.find("Fait à Alger")
text = text[start:end if end != -1 else None]

# 2. Remove running headers and lone page numbers
text = re.sub(r"Relations de travail+\s*Art\.?\s*\d+", " ", text)
text = re.sub(r"Loi n° 90-11 du 21/04/1990\s*Art\.?\s*\d+(?:\s*bis)?", " ", text)
text = re.sub(r"(?m)^\s*\d{1,3}\s*$", " ", text)

# 3. Rejoin words cut by hyphens, but keep real compounds (ci-dessus, celui-ci, là)
def dehyphen(m):
    a, b = m.group(1), m.group(2)
    if a.lower() == "ci" or b in ("ci", "là"):
        return a + "-" + b
    return a + b

text = re.sub(r"\b([a-zà-ÿ]+)-\s+([a-zà-ÿ]+)", dehyphen, text)
text = re.sub(r"\s+", " ", text)

# 3b. Known manual fixes and spacing
text = text.replace("demi -heure", "demi-heure")
text = text.replace("l er juillet", "1er juillet")
text = text.replace("etla productivité", "et la productivité")
text = text.replace("-ne pas divulguer", "- ne pas divulguer")
text = text.replace("(2 1)", "(21)")
text = text.replace("ler degré", "1er degré")
text = text.replace("réglementation, accepter les contrôles", "réglementation, - accepter les contrôles")
text = re.sub(r"\s+,", ",", text)                        # "continue ,l'" -> "continue,l'"
text = re.sub(r"([,;:])(?=[A-Za-zÀ-ÿ])", r"\1 ", text)   # "besoin,le" -> "besoin, le"
# 4. Split on article markers
marker = re.compile(
    r"(?:Article|Art\.?)\s+(ler|1er|\d+(?:-\d+)?(?:\s+(?:bis|ter|quater))?)\.?\s*[-–—]\s*"
)
matches = list(marker.finditer(text))

HEADING = re.compile(r"\s+(?=(?:TITRE\s+[IVX]+|Chapitre\s+[IVX]+|Section\s+\d+)\b)")

articles = []
structure = {}   # article number -> heading text that follows it
for i, m in enumerate(matches):
    num = re.sub(r"\s+", " ", m.group(1).replace("ler", "1").replace("1er", "1")).strip()
    stop = matches[i + 1].start() if i + 1 < len(matches) else len(text)
    content = text[m.end():stop].strip()

    # cut the heading that follows the article
    parts = HEADING.split(content, maxsplit=1)
    content = parts[0].strip()
    if len(parts) > 1:
        structure[num] = parts[1].strip()

    # remove stray page numbers
    content = re.sub(r"(?<=[.;,:])\s+\d{1,2}\s+(?=[-A-ZÀ-Ý])", " ", content)  # in the middle
    content = re.sub(r"(?<=[.;:,])(?:\s+\d{1,2})+$", "", content)               # at the end
    articles.append((num, content))

with open(OUT, "w", encoding="utf-8") as f:
    blocks = []
    for n, c in articles:
        blocks.append(f"Art. {n} - {c}")
        if n in structure:
            blocks.append(f"# {structure[n]}")
    f.write("\n\n".join(blocks) + "\n")

# 5. Verification
nums = [n for n, _ in articles]
base = {int(re.match(r"\d+", n).group()) for n in nums}
print("Articles parsed:", len(articles))
print("Missing:", sorted(set(range(1, 159)) - base))
print("Unexpected:", sorted(base - set(range(1, 159))))
print("Duplicates:", sorted({n for n in nums if nums.count(n) > 1}))
print("Variants (bis/ter/-1...):", [n for n in nums if not n.isdigit()])
print("Headings found:", len(structure))
