import re
from collections import Counter

raw = open("data/raw/loi_90_11_wipo_original.txt", encoding="utf-8").read()
raw = raw[raw.find("Article ler"):raw.find("Fait à Alger")]
out = open("data/processed/loi_90_11.txt", encoding="utf-8").read()
out = "\n".join(l for l in out.splitlines() if l.startswith("Art."))

PAT = r"\(\d+\)|\d+\s?%|\d[\d.]*\s?DA"

def figures(t):
    return Counter(re.sub(r"\s", "", m) for m in re.findall(PAT, t))

a, b = figures(raw), figures(out)
print("Only in source :", dict(a - b))
print("Only in output :", dict(b - a))