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

# 3. Rejoin words cut by hyphens ("admi- nistrations"), but keep "ci-dessus"
def dehyphen(m):
    return m.group(1) + "-" + m.group(2) if m.group(1) == "ci" else m.group(1) + m.group(2)

text = re.sub(r"\b([a-zà-ÿ]+)-\s+([a-zà-ÿ])", dehyphen, text)
text = re.sub(r"\s+", " ", text)

# 4. Split on article markers
marker = re.compile(
    r"(?:Article|Art\.?)\s+(ler|1er|\d+(?:-\d+)?(?:\s+(?:bis|ter|quater))?)\.?\s*[-–—]\s*"
)
matches = list(marker.finditer(text))

articles = []
for i, m in enumerate(matches):
    num = re.sub(r"\s+", " ", m.group(1).replace("ler", "1").replace("1er", "1")).strip()
    stop = matches[i + 1].start() if i + 1 < len(matches) else len(text)
    content = text[m.end():stop].strip()
    content = re.sub(r"(?<=[.;:,])\s+\d{1,2}$", "", content)  # trailing page number
    articles.append((num, content))

with open(OUT, "w", encoding="utf-8") as f:
    f.write("\n\n".join(f"Art. {n} - {c}" for n, c in articles) + "\n")

# 5. Verification
nums = [n for n, _ in articles]
base = {int(re.match(r"\d+", n).group()) for n in nums}
print("Articles parsed:", len(articles))
print("Missing:", sorted(set(range(1, 159)) - base))
print("Unexpected:", sorted(base - set(range(1, 159))))
print("Duplicates:", sorted({n for n in nums if nums.count(n) > 1}))
print("Variants (bis/ter/-1...):", [n for n in nums if not n.isdigit()])