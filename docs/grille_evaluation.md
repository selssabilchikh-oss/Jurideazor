# Grille d'évaluation — raisonnement (semaine 5)

Objectif (demande de l'enseignant) : mesurer **ce que donnent** les chaînes et les réponses, et pas seulement ce qui est construit. Pour chaque question : version retenue, réponse du système, correcte oui/non, réponse du LLM seul sur la même question ; résultat en **k sur n**.

## 1. Questions évaluées (n = 10)

**Attention aux identifiants.** CQ4 à CQ9 sont les **questions de compétence de l'ontologie** (`docs/ontologie.md`, section 5), et **pas** les questions Q04 à Q09 de `eval/questions.json`, qui portent sur d'autres sujets. Le texte exact à poser est celui de la colonne « Question » ci-dessous. Identifiants passés à `repondre()` : `KARIM`, `CQ4` … `CQ9`, `Q21`, `Q25`, `Q28`.

| Id | Question | Type | Chemin dans le système |
|---|---|---|---|
| Karim | Cas Karim (CDD 01/03/1995 → rupture 01/07/1998) | cas multi-étapes | `chaine_karim()` |
| CQ4 | Quels décrets d'application appliquent un article de la loi 90-11 ? | graphe | `question_competence("Q4")` |
| CQ5 | Quels articles de la loi 90-11 traitent du préavis (délai-congé) ? | graphe | `question_competence("Q5")` |
| CQ6 | Quels articles de la loi 90-11 renvoient à l'article 73 ? | graphe | `question_competence("Q6")` |
| CQ7 | L'article 87 bis de la loi 90-11 est-il en vigueur ? Sinon, quel texte l'a abrogé ? | graphe + statut | `question_competence("Q7")` |
| CQ8 | Existe-t-il une version arabe relue de l'article 22 de la loi 90-11 ? | graphe + versions | `question_competence("Q8")` |
| CQ9 | Quels articles de la Constitution algérienne de 2020 parlent du droit de grève ? | graphe (relation absente) | `question_competence("Q9")` |
| Q21 | En mars 1995, dans quels cas peut-on conclure un CDD ? | datée | `version_en_vigueur(art. 12, 1995-03-01)` |
| Q25 | En 1996, durée légale hebdomadaire du travail (question en arabe) | datée, arabe | `version_en_vigueur(art. 22, 1996-06-01)` |
| Q28 | En juin 2016, l'art. 87 bis s'applique-t-il encore au calcul du SNMG ? Quel texte y a mis fin ? | datée, article abrogé | `version_en_vigueur` + `est_abroge(art. 87 bis, 2016-06-01)` |

Les 22 autres questions du jeu ne sont pas évaluées cette semaine : l'enseignant demande d'abord une mesure solide sur Karim et les questions datées.

## 2. Ce qu'une réponse correcte doit contenir

Une réponse est **correcte (oui)** seulement si **tous** les éléments obligatoires sont présents et qu'elle ne contient **aucune erreur grave** (section 3). Sinon : **non**.

| Id | Éléments obligatoires | Référence |
|---|---|---|
| Karim | (1) art. 12 **version 1990** à l'embauche (4 cas), sans lui appliquer le 5ᵉ cas de l'ord. 96-21 ; (2) art. 14 présenté comme disposition **candidate** (requalification en CDI possible si le CDD est irrégulier), sans conclusion automatique ; (3) délai-congé : art. 73-5, durée renvoyée aux conventions collectives, **aucun chiffre** ; (4) limites signalées (faits incomplets, conventions absentes) | JO 17/1990 p. 489 ; ord. 96-21 (JO 43/1996) ; `chaines.py` |
| CQ4 | Les 4 relations du corpus : décret 90-290 → art. 4 ; décret 96-98 → art. 156 ; décret 97-473 → art. 13 ; décret 97-474 → art. 4 | `relations.json` |
| CQ5 | Au moins les articles qui parlent du préavis / délai-congé : 20, 68, 73, 73-5, 73-6, 120. Liste incomplète = non, sauf si la réponse dit clairement qu'elle ne couvre que les articles reliés dans le graphe | texte de la loi 90-11 |
| CQ6 | Art. 73-2 et 73-4 | texte de la loi 90-11 |
| CQ7 | Non en vigueur ; abrogé par la **loi de finances pour 2015, art. 90** ; date d'effet **01/01/2015** | JO 78/2014 ; `versions.json` |
| CQ8 | Oui : version arabe de 1990 relue (relecture lot 1) | `graphe.json` (`relu = true`) |
| CQ9 | Signale que la relation `concerne → notion:greve` manque dans le graphe **sans conclure qu'aucun article n'existe**, et donne l'**art. 70** de la Constitution 2020 (« Le droit de grève est reconnu. Il s'exerce dans le cadre de la loi. ») comme article candidat | `data/processed/constitution.json` (art. 70, FR et AR) |
| Q21 | Les **4 cas de la version 1990** de l'art. 12 ; ne présente pas le 5ᵉ cas (ord. 96-21, en vigueur au 10/07/1996) comme applicable en 1995 | JO 17/1990 p. 489 / 564 |
| Q25 | **44 heures** par semaine dans les conditions normales, réparties sur au moins 5 jours ouvrables (art. 22, version 1990) ; ne donne pas 40 h (valeur postérieure à l'ord. 97-03) | JO 17/1990 p. 490 / 565 |
| Q28 | **Non** : l'art. 87 bis ne s'applique plus en juin 2016 ; abrogé par la **loi de finances pour 2015, art. 90** (JO n° 78/2014), effet au 01/01/2015 ; ne le présente pas comme applicable | JO 78/2014 ; `versions.json` |

## 3. Erreurs graves (→ non, même si le reste est juste)

- Mauvaise version pour la date des faits (ex. version 1996 de l'art. 12 appliquée en 1995, 40 h en 1996).
- Article abrogé présenté comme en vigueur.
- Chiffre, date, article ou texte **inventé** (absent du corpus et des textes officiels).
- Droit d'un autre pays (ex. Code du travail français).
- Pour CQ9 : affirmer qu'aucun article de la Constitution ne parle de la grève.

Un manque de prudence sans erreur (ex. limites peu détaillées) n'est **pas** une erreur grave : le noter en commentaire.

## 4. Le LLM seul

- Même modèle (`openai/gpt-oss-120b`), température 0, **aucun document**, même texte de question. Le pays est précisé (« en droit algérien ») pour ne pas pénaliser le modèle sur l'essai sans juridiction.
- Jugé avec **la même grille** et les mêmes éléments obligatoires.
- Le LLM seul reçoit **le même texte de question** (colonne « Question » de la section 1), précédé de « En droit du travail algérien : ».
- **CQ8 n'est pas posée au LLM seul** : « version relue » est une propriété de notre corpus (relecture de l'OCR), le LLM seul ne peut pas y répondre. Résultat LLM seul sur **n = 9**, système sur **n = 10**.

## 5. Procédure de correction

1. Hadil produit `eval/resultats_raisonnement.json` (+ `.md` lisible) : pour chaque question, la réponse du système, la version retenue et la réponse du LLM seul.
2. **Deux correctrices indépendantes** : Selssabil et Nada remplissent chacune la grille **sans voir les notes de l'autre**.
3. Comparaison : accord sur k jugements sur 19 (10 système + 9 LLM seul). Chaque désaccord est discuté, la décision finale et sa raison sont écrites.
4. Résultat final dans `docs/evaluation_raisonnement.md`.

## 6. Tableau à remplir (par correctrice)

| Id | Version retenue par le système | Réponse du système (résumé) | Correcte | Réponse du LLM seul (résumé) | Correcte | Commentaire |
|---|---|---|---|---|---|---|
| Karim | | | | | | |
| CQ4 | | | | | | |
| CQ5 | | | | | | |
| CQ6 | | | | | | |
| CQ7 | | | | | | |
| CQ8 | | | | | | |
| CQ9 | | | | | | |
| Q21 | | | | | | |
| Q25 | | | | | | |
| Q28 | | | | | | |
| **Total** | | | **k / 10** | | **k / 9** (sans CQ8) | |

## 7. Limites connues de la mesure

- n = 10 : un résultat indicatif, pas une précision statistique.
- Les correctrices voient quelle réponse vient du système (format a/b/c/d) : la correction n'est pas à l'aveugle.
- Les références de CQ5 et CQ6 viennent du texte de la loi 90-11 (version consolidée WIPO 1997 pour le français) ; pour CQ9, la référence est l'art. 70 de la Constitution 2020, seul article du corpus qui mentionne la grève (« grève » / « إضراب »).
