import re

t = open("data/processed/loi_90_11.txt", encoding="utf-8").read()

for m in re.finditer(r"[a-zà-ÿ][A-ZÀ-Ý]", t):
    print("CASE :", t[max(0, m.start()-25):m.end()+25].replace("\n", " "))

for w in sorted(set(re.findall(r"\w{19,}", t))):
    print("LONG :", w)

for line in t.splitlines():
    if not line.startswith("Art."):
        continue
    body = line.split(" - ", 1)[1]
    for m in re.finditer(r"(?<=[.;,:])\s+\d{1,2}\s+(?=[-A-ZÀ-Ý])", body):
        print("PAGE :", line[:12], "...", body[max(0, m.start()-25):m.end()+25])
    for m in re.finditer(r"[,;:][A-Za-zÀ-ÿ]|\s,|\bler\b|\(\d \d\)", body):
        print("SPACE:", line[:12], "...", body[max(0, m.start()-25):m.end()+25])