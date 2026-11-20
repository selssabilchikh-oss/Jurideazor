# Journal de bord — HexaMinds (Jurideazor)

## Semaine 1 — du 10/11 au 13/11/2026

### Organisation
- Création du dépôt GitHub et invitation des 6 membres
- Règle de travail : une branche par tâche + Pull Request, revue par la cheffe de projet
- Structure des dossiers, `.gitignore` (clé API et PDF exclus), `requirements.txt`
- Répartition des tâches de la semaine entre les 6 membres

### Travail réalisé
| Membre | Tâche | État |
|---|---|---|
| Selssabil | Mission + question-test, organisation Git, revue des PR | ✅ PR #1, #5 |
| Ikram | Texte de la loi 90-11 depuis WIPO Lex, nettoyage | ✅ PR #2 |
| Nada | Collecte automatique de numéros du JORADP + extraction du texte | ✅ PR #3 |
| Hadil | Premier jeu de 12 questions classées par niveau | ✅ PR #4 |
| Rihab | Tableau des 7 textes modifiant la loi 90-11 | ✅ PR #6 |
| Umm Kaltum | Script de test du LLM seul (Groq) | ✅ PR #7 |

### Constats
- La loi 90-11 contient 172 articles dans la version de WIPO Lex :
  158 articles d'origine + 73-1 à 73-6 + 8 articles « bis / ter / quater »
  ajoutés par des textes ultérieurs.
- Le tableau des versions (7 textes) concorde avec les 172 articles
  du texte WIPO (version 1997).
- La loi 22-16 (2022) ajoute les articles 56 bis à 56 bis 6, absents
  de la version WIPO : à intégrer.
- Le texte nettoyé contient encore des titres collés aux articles, des mots
  collés et un passage manquant (art. 7) : corrections prévues.
- Le modèle commun a été annoncé : `openai/gpt-oss-120b` (Groq).
  Clé Groq testée avec succès (code 200).
- Test du LLM seul (2 essais) : sans documents, le modèle répond en droit
  français si le pays n'est pas précisé, puis invente des textes et cite
  de mauvais articles en droit algérien (détails dans `llm_seul.md`).

### Difficultés
- Coupures de connexion avec GitHub (push/pull à refaire)
- 6 des 7 textes modificatifs datent d'avant 2002 : ce sont des scans,
  l'OCR est nécessaire
- Le jeu de questions est en anglais : à traduire en français

### Prévu semaine 2
- OCR des textes modificatifs scannés, en priorité l'ordonnance 96-21
  (JO n° 43 de 1996), qui modifie l'article 12 (CDD) au cœur de la
  question-test (Selssabil)
- Télécharger le JO n° 49 de 2022 et extraire la loi 22-16 (Nada)
- Corrections du texte 90-11 + ajout des articles 56 bis + version arabe (Ikram)
- Questions traduites en français + 5 questions en arabe (Hadil)
- Découpage en articles, embeddings, comparaison BM25 / sémantique


## Semaine 2

### Lundi 16/11
- Ikram : loi 90-11 corrigée (mots collés, art. 7) → 172 articles. Les 7 articles ajoutés par la loi 22-16 (56 bis à 56 bis 6) sont séparés dans loi_22_16.txt. PR fusionnée.
- Selssabil : OCR de l'ordonnance 96-21 (JO n° 43/1996) avec Tesseract + mesure sur une référence (art. 1er à 6).
  v1 (page entière) : CER 7,32 %, nombres 34/45. v2 (colonne par colonne) : CER 2,62 %, nombres 40/45. Voir docs/ocr.md.
- Rihab : début du découpage en articles sur le texte corrigé.

### Vendredi 20/11
- Vérification complète du dépôt (script) → liste des manques de la semaine.
- Découpage du texte arabe de la loi 90-11, puis nouvelle OCR arabe
  (colonnes de droite à gauche, 3 lectures fusionnées) : 155 articles sur 158.
  articles.json : 334 articles (179 FR + 155 AR).
- Jeu de test v3 : 20 questions avec articles de référence et réponse
  attendue (dont 5 en arabe et 4 hors corpus) + eval/questions.json.
- Script d'évaluation eval/run_eval.py (Recall@5, MRR, refus, par niveau
  et par langue).
- Remarque 1 : liste des textes modificatifs vérifiée (NATLEX, WIPO Lex) ;
  8e texte trouvé : loi de finances 2015 (art. 87 modifié, 87 bis abrogé).
- Corrections : art. 73-4 (numéro de page dans le texte), requirements.txt
  (groq, sentence-transformers, faiss-cpu, numpy).