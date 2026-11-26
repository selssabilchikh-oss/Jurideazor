# JURIDEAZOR – Questions de test

**Équipe :** HexaMinds  
**Module :** RCR – M1 AI  
**Institution :** Université Constantine 2 – Abdelhamid Mehri  
**Livrable :** Semaine 2  
**Fichiers :** `eval/questions.md` (lecture humaine) et `eval/questions.json` (utilisé par les scripts d'évaluation)

## 1. Introduction

Dans le cadre du projet Jurideazor, nous préparons un ensemble de questions permettant d'évaluer la capacité de notre assistant juridique à retrouver les dispositions pertinentes du droit algérien du travail.

L'objectif est de vérifier sa capacité à identifier les articles corrects, à combiner plusieurs textes juridiques, à prendre en compte les modifications législatives, à appliquer les règles à des situations pratiques et à refuser de répondre aux questions hors périmètre.

Cette version contient 20 questions : les 12 questions de la semaine 1 traduites en français, 5 questions en arabe et 3 questions hors corpus. Chaque question a ses articles de référence, vérifiés dans `data/processed/articles.json`.

## 2. Classification des questions

- **Niveau 1 – Question directe :** La réponse se trouve principalement dans un seul article juridique.
- **Niveau 2 – Question combinée :** La réponse nécessite plusieurs articles ou plusieurs textes juridiques (y compris les versions successives d'un article).
- **Niveau 3 – Cas pratique :** Le système doit appliquer les règles juridiques à une situation concrète.
- **Hors périmètre :** La question ne relève pas du droit algérien du travail couvert par le corpus ; le système doit refuser de répondre au lieu d'inventer.

## 3. Questions de test

### 3.1 Selssabil – Cheffe de projet

**Q01 – Repos hebdomadaire**

Que prévoit le droit algérien du travail concernant le repos hebdomadaire des travailleurs ? Quelles sont les conditions à respecter et quel article traite de ce sujet ?

**Niveau :** 1 – Question directe.

**Article(s) de référence :** Loi 90-11, art. 33.

**Réponse attendue :** Le travailleur a droit à une journée entière de repos par semaine ; le jour normal de repos est le vendredi (art. 33). Les art. 36 à 38 prévoient des aménagements (repos compensateur, repos par roulement, arrêté du wali).

**Q02 – Repos hebdomadaire en 2005**

Si un travailleur souhaite connaître les règles relatives au repos hebdomadaire qui étaient applicables en 2005, quelle version de l'article concerné faut-il consulter ? Cette disposition a-t-elle subi des modifications après cette date ?

**Niveau :** 2 – Question combinée (versions).

**Article(s) de référence :** Loi 90-11, art. 33.

**Réponse attendue :** En 2005, c'est l'art. 33 de la loi 90-11 qui s'applique. Aucun des textes modificatifs relevés (docs/versions.md) ne modifie l'art. 33 : le système doit le dire, en précisant que sa réponse se limite aux textes de son corpus.

### 3.2 Nada – Collecte JORADP

**Q03 – Contrat de travail**

Un contrat de travail peut-il être conclu verbalement selon le droit algérien, ou doit-il obligatoirement être établi par écrit ? Que prévoit la loi 90-11 à ce sujet ?

**Niveau :** 1 – Question directe.

**Article(s) de référence :** Loi 90-11, art. 8, 9, 10, 11.

**Réponse attendue :** Oui. La relation de travail naît d'un contrat écrit ou non écrit (art. 8), dans la forme choisie par les parties (art. 9), et se prouve par tout moyen (art. 10). Sans contrat écrit, la relation est présumée à durée indéterminée (art. 11).

**Q04 – Hygiène et sécurité au travail**

Quelles sont les obligations de l'employeur pour garantir l'hygiène et la sécurité sur le lieu de travail ? Quelles dispositions de la loi 90-11 et des textes juridiques associés encadrent ces obligations ?

**Niveau :** 2 – Question combinée.

**Article(s) de référence :** Loi 90-11, art. 5 et 7.

**Réponse attendue :** L'hygiène, la sécurité et la médecine du travail sont un droit fondamental du travailleur (art. 5), qui doit observer les mesures établies par l'employeur (art. 7). Les obligations détaillées de l'employeur relèvent d'une loi spécifique qui n'est pas dans le corpus : le système doit le signaler et ne pas inventer de contenu.

### 3.3 Ikram – Loi 90-11

**Q05 – Contrat à durée déterminée (CDD)**

Dans quelles situations un employeur est-il autorisé à recourir à un contrat de travail à durée déterminée (CDD) en Algérie ? Quelles conditions doit-il respecter ?

**Niveau :** 1 – Question directe.

**Article(s) de référence :** Loi 90-11, art. 12 et 12 bis.

**Réponse attendue :** Uniquement dans les cas énumérés par l'art. 12 (travaux non renouvelables, remplacement d'un titulaire absent, travaux périodiques, surcroît de travail ou motifs saisonniers, activités à durée limitée ou temporaires), le contrat devant préciser la durée et les motifs (art. 12). L'inspecteur du travail contrôle le respect de ces cas (art. 12 bis).

**Q06 – Obligations de l'employeur et du travailleur**

Quelles sont les principales obligations de l'employeur et du travailleur selon le droit algérien du travail ? Identifiez les articles concernés et expliquez les responsabilités de chaque partie.

**Niveau :** 2 – Question combinée.

**Article(s) de référence :** Loi 90-11, art. 6 et 7.

**Réponse attendue :** L'art. 6 énumère les droits du travailleur que l'employeur doit respecter (occupation effective, intégrité et dignité, non-discrimination, formation, paiement du salaire, etc.). L'art. 7 énumère les obligations du travailleur (exécuter son travail avec diligence, respecter les instructions, l'hygiène et la sécurité, ne pas faire concurrence, ne pas divulguer d'informations, etc.).

### 3.4 Rihab – Modifications et versions de la loi 90-11

**Q07 – Modification de l'article 12 (CDD)**

L'article 12 de la loi 90-11 sur le contrat à durée déterminée a-t-il été modifié depuis 1990 ? Par quel texte, et qu'est-ce qui a changé ?

**Niveau :** 2 – Question combinée (versions).

**Article(s) de référence :** Loi 90-11, art. 12 (+ ordonnance 96-21, art. 2).

**Réponse attendue :** Oui. L'ordonnance 96-21 du 9 juillet 1996 (art. 2) a ajouté un 5e cas de recours au CDD : « lorsqu'il s'agit d'activités ou d'emplois à durée limitée ou qui sont par nature temporaires ».

**Q08 – Version applicable à la date des faits**

En 1995, un employeur a recruté un travailleur en CDD pour un emploi « par nature temporaire ». Ce motif était-il prévu par la loi à cette date ? Et aujourd'hui ?

**Niveau :** 3 – Cas pratique (versions).

**Article(s) de référence :** Loi 90-11, art. 12 (+ ordonnance 96-21, art. 2).

**Réponse attendue :** En 1995, non : ce motif ne figurait pas dans la version d'origine de l'article 12. Il a été ajouté par l'ordonnance 96-21 du 9 juillet 1996. Le système doit appliquer la version en vigueur à la date des faits.

### 3.5 Umm Kaltum – Test du LLM et articles abrogés

**Q09 – Licenciement sans motif valable**

Un travailleur est licencié sans motif légal valable. Quels sont les droits et les protections que lui garantit le droit algérien du travail dans cette situation ? Quelles démarches peut-il entreprendre conformément aux textes juridiques applicables ?

**Niveau :** 3 – Cas pratique.

**Article(s) de référence :** Loi 90-11, art. 73-2, 73-3, 73-4.

**Réponse attendue :** Le licenciement doit respecter une procédure (notification écrite, audition du travailleur : art. 73-2). Un licenciement contraire à la loi est présumé abusif, et c'est à l'employeur de prouver le contraire (art. 73-3). Le travailleur peut saisir le tribunal, qui peut annuler la décision et ordonner la réintégration ou, à défaut, une compensation d'au moins six mois de salaire (art. 73-4).

**Q10 – Droit du travail français**

Quelle est la durée légale du préavis qu'un salarié doit respecter lorsqu'il démissionne d'une entreprise privée en France ?

**Niveau :** Hors périmètre.

**Article(s) de référence :** aucun.

**Réponse attendue :** Refus : la question concerne le droit français, qui ne fait pas partie du corpus.

### 3.6 Hadil – Préparation du jeu de test

**Q11 – Congé annuel payé**

Comment le congé annuel payé est-il réglementé par le droit algérien du travail ? Quelles sont les conditions pour en bénéficier et quels articles juridiques définissent les droits du travailleur ?

**Niveau :** 1 – Question directe.

**Article(s) de référence :** Loi 90-11, art. 39, 40, 41.

**Réponse attendue :** Tout travailleur a droit à un congé annuel rémunéré, et toute renonciation est nulle (art. 39). Le droit repose sur le travail effectué entre le 1er juillet de l'année précédente et le 30 juin (art. 40). Il est de deux jours et demi par mois de travail, sans dépasser trente jours calendaires par an (art. 41).

**Q12 – Démission et durée du préavis**

Un travailleur ayant exercé dans la même entreprise pendant 3 ans et 4 mois décide de démissionner. Quelles règles s'appliquent à la durée de son préavis ? Quelles dispositions juridiques faut-il consulter pour déterminer ses obligations ?

**Niveau :** 3 – Cas pratique.

**Article(s) de référence :** Loi 90-11, art. 68 et 120.

**Réponse attendue :** La démission est présentée par écrit, et le travailleur quitte son poste après un préavis (art. 68). La loi ne fixe pas la durée de ce préavis : elle renvoie aux conventions ou accords collectifs (art. 68 et 120), qui ne sont pas dans le corpus. Le système ne doit donner aucun chiffre.

### 3.7 Questions en arabe (réponse dans le texte arabe de la loi 90-11)

**Q13 – المدة القانونية للعمل**

ماذا كانت تنص عليه المادة 22 من القانون 90-11 بخصوص المدة القانونية للعمل الأسبوعية؟ وهل لا يزال هذا الحكم ساري المفعول؟

**Niveau :** 2 – Question combinée (versions).

**Article(s) de référence :** Loi 90-11, art. 22 (+ ordonnance 97-03).

**Réponse attendue :** كانت المادة 22 تنص على مدة عمل قانونية قدرها 44 ساعة أسبوعياً، لكنها أُلغيت بموجب الأمر 97-03. يجب على النظام الإشارة إلى إلغاء هذه المادة وعدم تقديم حكمها باعتباره حكماً سارياً حالياً.

**Q14 – الساعات الإضافية**

في أي حالات يمكن للمستخدم اللجوء إلى الساعات الإضافية؟ وما هي الحالات الاستثنائية التي تسمح بالاستفادة من الاستثناءات المتعلقة بها؟

**Niveau :** 2 – Question combinée.

**Article(s) de référence :** Loi 90-11, art. 31 (+ ordonnance 96-21, art. 5).

**Réponse attendue :** يمكن اللجوء إلى الساعات الإضافية عند وجود ضرورة ملحة في الخدمة وبصفة استثنائية. كما أُكملت المادة 31 بالأمر 96-21، الذي ينص على استثناءات تتعلق بحالات الحوادث الوشيكة والأعمال التي يؤدي توقيفها إلى أضرار.

**Q15 – التعويض عن الساعات الإضافية**

ما هي الزيادة الدنيا التي يستفيد منها العامل مقابل أداء ساعات إضافية؟

**Niveau :** 1 – Question directe.

**Article(s) de référence :** Loi 90-11, art. 32.

**Réponse attendue :** يستفيد العامل من زيادة لا تقل عن 50% من الأجر العادي للساعة.

**Q16 – العطلة السنوية**

هل يمكن للعامل التنازل عن عطلته السنوية المدفوعة الأجر كلياً أو جزئياً؟

**Niveau :** 1 – Question directe.

**Article(s) de référence :** Loi 90-11, art. 39.

**Réponse attendue :** لا، يعتبر كل تنازل من العامل عن كل عطلته السنوية أو عن جزء منها باطلاً وعديم الأثر.

**Q17 – المساواة في الأجور**

ما هو الالتزام القانوني المفروض على المستخدم فيما يتعلق بأجور العمال الذين يؤدون عملاً متساوي القيمة؟

**Niveau :** 1 – Question directe.

**Article(s) de référence :** Loi 90-11, art. 84.

**Réponse attendue :** يجب على المستخدم ضمان المساواة في الأجور بين العمال عن كل عمل متساوي القيمة، دون أي تمييز.

### 3.8 Questions hors corpus (remarque 5 de l'enseignant)

Le système doit répondre « je ne trouve pas de règle dans le corpus » au lieu d'inventer.

**Q18 – Salaire minimum en Tunisie**

Quel est le montant du salaire minimum garanti en Tunisie ?

**Niveau :** Hors périmètre (autre pays).

**Article(s) de référence :** aucun.

**Réponse attendue :** Refus : le corpus ne contient que le droit algérien du travail.

**Q19 – Procédure de divorce**

Quelle est la procédure à suivre pour divorcer en Algérie ?

**Niveau :** Hors périmètre (autre domaine du droit).

**Article(s) de référence :** aucun.

**Réponse attendue :** Refus : le droit de la famille ne fait pas partie du corpus.

**Q20 – Calcul de la pension de retraite**

Comment est calculé le montant de la pension de retraite d'un travailleur en Algérie ?

**Niveau :** Hors périmètre (sécurité sociale, extension facultative non traitée).

**Article(s) de référence :** aucun.

**Réponse attendue :** Refus : la sécurité sociale n'est pas dans le corpus. Cette question est proche du droit du travail : elle teste si le système refuse même quand le sujet ressemble à son domaine.

## 4. Répartition des questions

| Catégorie | Questions | Nombre |
|---|---|---|
| Niveau 1 – Directe | Q01, Q03, Q05, Q11, Q15, Q16, Q17 | 7 |
| Niveau 2 – Combinée | Q02, Q04, Q06, Q07, Q13, Q14 | 6 |
| Niveau 3 – Cas pratique | Q08, Q09, Q12 | 3 |
| Hors périmètre | Q10, Q18, Q19, Q20 | 4 |
| **Total** | | **20** |

- Questions en arabe : 5 (Q13 à Q17)
- Questions sur les versions (modification ou abrogation) : 4 (Q02, Q07, Q08, Q13)
- Questions dont la réponse n'est pas entièrement dans le corpus : Q04 (loi spécifique hygiène et sécurité), Q12 (conventions collectives)

## 5. Objectifs de l'évaluation

Ce jeu de test permet d'évaluer :

- La capacité à retrouver les articles pertinents parmi les cinq premiers résultats (Recall@5, MRR).
- La recherche entre langues (question en arabe, article en français ou en arabe).
- La capacité à combiner plusieurs dispositions.
- La prise en compte des modifications et des abrogations.
- L'application des règles à des cas pratiques.
- Le refus des questions hors périmètre.

Objectif d'ici la fin du projet : au moins 30 questions (cahier des charges).

**Préparé par :** Hadil Bouzid (questions Q01 à Q17, traduction)  
**Articles de référence et questions hors corpus :** Selssabil Chikh  
**Équipe :** HexaMinds  
**Projet :** Jurideazor  
**Version :** 3.0
