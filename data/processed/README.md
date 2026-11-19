
# Law 90-11: cleaned text

## Sources
- **Law 90-11 (1997 version):** WIPO Lex (Algeria DZ039, Code du Travail, Loi 90-11 as amended up to 1997)
  - URL: https://www.wipo.int/wipolex/fr/legislation/details/14834
  - Downloaded: 11/11/2026
- **Articles 56 bis to 56 bis 6:** Loi n° 22-16 du 20 juillet 2022, JORA n° 49 (pages 10-11)
  - URL: https://www.joradp.dz/FTP/jo-francais/2022/F2022049.pdf
  - Downloaded: 16/11/2026

## Version
- WIPO text of 1997: 172 units (articles 1-158, plus bis/ter/quater and 73-1 to 73-6).
- Articles 56 bis to 56 bis 6 (Loi 22-16) are NOT included in this file. They are stored separately in `loi_22_16.txt`.
- Art. 64 keeps its 1997 wording (see Corrections).

## Cleaning
- Script: `src/parse/clean_loi.py` (ftfy, header removal, de-hyphenation, heading separation).
- Script: `src/parse/add_loi_22_16.py` (extracts Loi 22-16 and its seven new articles into separate files).
- Run order: `clean_loi.py`, then `add_loi_22_16.py`.
- Check: `src/parse/check_loi.py`.

## Corrections
- Headings (TITRE, Chapitre, Section) are separate lines starting with "# ".
- Typos kept as in the WIPO source: art. 23 "d entre eux", art. 24 "Dans, les", art. 31 missing period, art. 93 bis "199".
- Articles 56 bis to 56 bis 6 are extracted from the official PDF by `add_loi_22_16.py`, not typed by hand.
- Art. 7: a "-" was added before "accepter les contrôles médicaux" at the project lead's request (not present in the WIPO text).
- Art. 64 was completed by Loi 22-16 art. 3 (new last item: "du congé pour création d'entreprise"). It is recorded in `ajouts_22_16.json`; the file keeps the 1997 wording.
- Loi 22-16 has no separate entry-into-force date; the publication date (20 juillet 2022) is used.

## Files
- `loi_90_11.txt`: the 172 articles of Law 90-11, one per block, in the format `Art. N - text`.
- `loi_22_16.txt`: header plus articles 56 bis to 56 bis 6.
- `loi_22_16_integral.txt`: the full text of Loi 22-16, including its five original articles.
- `ajouts_22_16.json`: metadata of Loi 22-16 (source, date, articles added, art. 64 completed).
