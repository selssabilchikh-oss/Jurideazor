
import re
from pathlib import Path

text = Path("data/processed/loi_90_11.txt").read_text(
    encoding="utf-8"
)

pattern = re.compile(
    r"\bArt\s*\.?\s*"
    r"(\d+(?:-\d+|\s+(?:bis|ter|quater))?)"
    r"\s*[-–—]",
    re.IGNORECASE
)


matches = list(pattern.finditer(text))

print("Articles detected:", len(matches))
print("\nFirst 30 article numbers:")

for match in matches[:30]:
    print(repr(match.group(1)))

print("\nExamples of matched headings:")

for match in matches[:5]:
    print(repr(text[match.start():match.end() + 60]))

from collections import Counter

numbers = [
    re.sub(r"\s+", " ", match.group(1)).strip()
    for match in matches
]

# 1. Check duplicates
counts = Counter(numbers)
duplicates = {
    number: count
    for number, count in counts.items()
    if count > 1
}

# 2. Check base article numbers
base_numbers = {
    int(re.match(r"\d+", number).group())
    for number in numbers
}

missing = sorted(set(range(1, 159)) - base_numbers)

# 3. Check special article numbers
variants = [
    number for number in numbers
    if not number.isdigit()
]

print("\n--- VALIDATION ---")
print("Total detected:", len(numbers))
print("Unique articles:", len(set(numbers)))
print("Duplicates:", duplicates)
print("Missing base numbers (1-158):", missing)
print("Special articles:", variants)

print("\n--- INVESTIGATE ARTICLE 73 ---")

for match in matches:
    if match.group(1).strip() == "73":
        start = max(0, match.start() - 80)
        end = min(len(text), match.end() + 180)

        print("\nPosition:", match.start())
        print("Context:")
        print(text[start:end])
        print("-" * 50)
