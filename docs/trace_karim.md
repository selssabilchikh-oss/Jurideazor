# Trace de la réponse — cas Karim

Généré par `python -m src.rag.trace`. Montre, étape par étape, ce que le système cherche, ce qu'il trouve dans le corpus et ce qu'il transmet au LLM. La réponse finale est dans `docs/reponse_karim.md`.

## 0. Faits extraits

```json
{
  "date_debut": "1995-03-01",
  "date_rupture": "1998-07-01",
  "type_contrat_declare": "CDD",
  "duree_initiale_declaree_mois": 6,
  "poste_declare": "permanent",
  "renouvellements_declares": "plusieurs, sans interruption",
  "preavis_declare": "aucun",
  "motif_ecrit_declare": false
}
```

## 1. Extraire les faits

Statut : **preuve_trouvee**

```json
{
  "anciennete": {
    "annees": 3,
    "mois": 4,
    "jours": 0
  }
}
```

## 2. Examiner les regles du CDD a la date d'embauche

Statut : **preuve_trouvee**

| Article | Date des faits | Méthode | Langue | Début | Fin | Texte source | JO | Extrait |
|---|---|---|---|---|---|---|---|---|
| loi:90-11/art:12 | 1995-03-01 | intervalles_de_validite | ar | 1990-04-25 | 1996-07-10 | loi:90-11 | JO n° 17 du 25/04/1990 | يمكن ابرام عقد العمل لمدة محدودة بالتوقيت الكامل أو التوقيت الجزئي في الحالات المنصوص عليه… |
| loi:90-11/art:12 | 1995-03-01 | intervalles_de_validite | fr | 1990-04-25 | 1996-07-10 | loi:90-11 | JO n° 17 du 25/04/1990 | Le contrat de travail peut être conclu pour une durée déterminée, à temps plein ou partiel… |
| loi:90-11/art:14 | 1995-03-01 | edition_du_graphe_sans_intervalle_de_validite | ar | absente | absente | JO n° 17/1990, édition arabe (OCR : loi_90_11_ar_v2_300dpi.txt) | — | يعتبر عقد العمل المبرم لمدة محدودة محدودة خلافا لما تنص عليه أحكام هذا القانون, عقد عمل لم… |

## 3. Verifier la disposition relative au CDD irregulier et a la requalification

Statut : **preuve_trouvee**

Article candidat : `loi:90-11/art:14`

| Article | Date des faits | Méthode | Langue | Début | Fin | Texte source | JO | Extrait |
|---|---|---|---|---|---|---|---|---|
| loi:90-11/art:14 | 1995-03-01 | edition_du_graphe_sans_intervalle_de_validite | ar | absente | absente | JO n° 17/1990, édition arabe (OCR : loi_90_11_ar_v2_300dpi.txt) | — | يعتبر عقد العمل المبرم لمدة محدودة محدودة خلافا لما تنص عليه أحكام هذا القانون, عقد عمل لم… |

## 4. Calculer l'anciennete

Statut : **preuve_trouvee**

```json
{
  "annees": 3,
  "mois": 4,
  "jours": 0
}
```

## 5. Identifier la disposition sur le delai-conge

Statut : **preuve_trouvee**

Article `loi:90-11/art:73-5` (statut dans le graphe : en vigueur) : Le licenciement ouvre droit, pour le travailleur qui n'a pas commis de faute grave, à un délai-congé dont la durée minimale est fixée dans les accords ou conventions collectives.

> Limite : La duree chiffree est renvoyee aux accords/conventions collectifs non presents dans le corpus.

## 6. Identifier les garanties procedurales et voies de recours documentees

Statut : **preuve_trouvee**

| Article | Statut dans le graphe | Versions avec contenu |
|---|---|---|
| loi:90-11/art:73-2 | en vigueur | 1 |
| loi:90-11/art:73-3 | en vigueur | 1 |
| loi:90-11/art:73-4 | en vigueur | 1 |
| loi:90-11/art:73-5 | en vigueur | 1 |
| loi:90-11/art:73-6 | en vigueur | 1 |

## 7. Comparer les versions a l'embauche et a la rupture

Statut : **preuve_trouvee**

**À l'embauche**

| Article | Date des faits | Méthode | Langue | Début | Fin | Texte source | JO | Extrait |
|---|---|---|---|---|---|---|---|---|
| loi:90-11/art:12 | 1995-03-01 | intervalles_de_validite | ar | 1990-04-25 | 1996-07-10 | loi:90-11 | JO n° 17 du 25/04/1990 | يمكن ابرام عقد العمل لمدة محدودة بالتوقيت الكامل أو التوقيت الجزئي في الحالات المنصوص عليه… |
| loi:90-11/art:12 | 1995-03-01 | intervalles_de_validite | fr | 1990-04-25 | 1996-07-10 | loi:90-11 | JO n° 17 du 25/04/1990 | Le contrat de travail peut être conclu pour une durée déterminée, à temps plein ou partiel… |
| loi:90-11/art:14 | 1995-03-01 | edition_du_graphe_sans_intervalle_de_validite | ar | absente | absente | JO n° 17/1990, édition arabe (OCR : loi_90_11_ar_v2_300dpi.txt) | — | يعتبر عقد العمل المبرم لمدة محدودة محدودة خلافا لما تنص عليه أحكام هذا القانون, عقد عمل لم… |

**À la rupture**

| Article | Date des faits | Méthode | Langue | Début | Fin | Texte source | JO | Extrait |
|---|---|---|---|---|---|---|---|---|
| loi:90-11/art:12 | 1998-07-01 | intervalles_de_validite | ar | 1996-07-10 | en vigueur | ord:96-21/art:2 | JO n° 43 du 10/07/1996 | يمكن ابرام عقد العمل لمدة محدودة بالتوقيت الكامل أو التوقيت الجزئي في الحالات المنصوص عليه… |
| loi:90-11/art:12 | 1998-07-01 | intervalles_de_validite | fr | 1996-07-10 | en vigueur | ord:96-21/art:2 | JO n° 43 du 10/07/1996 | Le contrat de travail peut être conclu pour une durée déterminée, à temps plein ou partiel… |
| loi:90-11/art:14 | 1998-07-01 | edition_du_graphe_sans_intervalle_de_validite | fr | absente | absente | — | — | Sans préjudice des autres effets de la loi, le contrat de travail conclu pour une durée dé… |
| loi:90-11/art:14 | 1998-07-01 | edition_du_graphe_sans_intervalle_de_validite | ar | absente | absente | JO n° 17/1990, édition arabe (OCR : loi_90_11_ar_v2_300dpi.txt) | — | يعتبر عقد العمل المبرم لمدة محدودة محدودة خلافا لما تنص عليه أحكام هذا القانون, عقد عمل لم… |

## 8. Citer les preuves et expliciter les limites

Statut : **limites_documentees**

- Le corpus fourni ne contient pas les conventions ou accords collectifs fixant la duree minimale du delai-conge.
- Les faits ne precisent pas si la rupture est disciplinaire ni la qualification juridique retenue ; les articles 73-2 a 73-4 ne doivent pas etre appliques automatiquement.
- Les relations du graphe et les versions disponibles ne suffisent pas, a elles seules, a etablir toutes les consequences juridiques d'une succession de CDD.

## Règles explicites appliquées (`regles.py`)

| Règle | Appel | Résultat |
|---|---|---|
| Version applicable | `version_en_vigueur(art. 12, 1995-03-01)` | version_disponible : 1990-04-25 → 1996-07-10, source loi:90-11 |
| Version applicable | `version_en_vigueur(art. 12, 1998-07-01)` | version_disponible : 1996-07-10 → en vigueur, source ord:96-21/art:2 |
| Abrogation | `est_abroge(art. 12, 1998-07-01)` | abrogé : False |
| Ancienneté | `anciennete(1995-03-01, 1998-07-01)` | {"annees": 3, "mois": 4, "jours": 0} |

## Écarts arabe / français pris en compte

Articles cités dans la chaîne : 12, 14, 73-2, 73-3, 73-4, 73-5, 73-6.

Aucun écart AR/FR documenté dans le tableau « Écarts constatés » ne concerne les articles cités.

## Appel au LLM

La chaîne ci-dessus (faits, versions, limites) et les écarts AR/FR sont envoyés au LLM dans un seul prompt ; le LLM rédige la réponse au format a/b/c/d sans ajouter de règle.

| Fichier de cache | Modèle | Version du prompt | Créé le | Appels pour générer |
|---|---|---|---|---|
| `karim_61c5a16db64fcb…` | openai/gpt-oss-120b | karim-v3 | 2026-12-04T20:55:44.450389+01:00 | 1 |
| `karim_a290494815d114…` | openai/gpt-oss-120b | karim-v1 | 2026-12-04T20:41:44.181517+01:00 | 1 |
| `karim_bed6b4b28a0052…` | openai/gpt-oss-120b | karim-v5 | 2026-12-04T21:00:50.859510+01:00 | 1 |
| `karim_da476829d8ab24…` | openai/gpt-oss-120b | karim-v2 | 2026-12-04T20:52:29.931428+01:00 | 1 |
| `karim_e2e3ab80f0b797…` | openai/gpt-oss-120b | karim-v4 | 2026-12-04T20:58:14.031455+01:00 | 1 |

## Conclusion de la chaîne

Le corpus permet d'identifier les dispositions candidates et de calculer l'anciennete, mais ne permet pas de fixer un delai-conge chiffre ni de conclure seul sur toutes les consequences de la rupture. Aucune reponse juridique non etayee n'est produite.
