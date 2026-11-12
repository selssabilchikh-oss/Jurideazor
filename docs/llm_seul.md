# Test du LLM seul (semaine 1)

- **Modèle :** openai/gpt-oss-120b (Groq), temperature 0
- **Documents fournis :** aucun
- **Script :** `src/rag/llm_seul.py` (Umm Kaltum)
- **Réponses brutes :** `llm_seul_reponse.md` (essai 1), `llm_seul_reponse_dz.md` (essai 2)

## Essai 1 — question sans préciser le pays
Le modèle répond entièrement en **droit français** (Code du travail,
art. L1242-2, conseil de prud'hommes) sans jamais citer la loi 90-11.

**Leçon :** notre question-test ne mentionnait pas l'Algérie. Elle
commence désormais par « En droit du travail algérien ».

## Essai 2 — « En droit du travail algérien »

| # | Type d'erreur | Ce que dit le modèle | Ce que dit notre corpus |
|---|---|---|---|
| 1 | Mauvais numéro d'article | Le CDD est régi par les art. 13 à 15 | Le CDD est à l'art. 12 (`loi_90_11.txt`) |
| 2 | Textes hors liste | Cite les textes 06-03, 18-05, 19-05, 20-03 comme modifiant la loi | Aucun ne figure parmi les 7 textes modificatifs (`versions.md`) |
| 3 | Versions oubliées | Ne cite ni 91-29, ni 96-21, ni 22-16 | L'ordonnance 96-21 modifie l'art. 12 en 1996, pendant le contrat de Karim |
| 4 | Jurisprudence invérifiable | Cite des décisions avec numéros (« T-96-012 ») | Références impossibles à vérifier ; jurisprudence hors périmètre |
| 5 | Un article pour tout | L'art. 13 couvrirait préavis, indemnités et dommages-intérêts | À vérifier article par article dans le corpus |
| 6 | Mauvais intitulé | « Code du travail algérien » | Loi 90-11 relative aux relations de travail |
| 7 | Conseil juridique | Section « Conseil pratique pour Karim » | Hors mission : le système informe, il ne conseille pas |
| 8 | Aucune incertitude | Jamais « je ne sais pas » ni « à vérifier » | Règle 2 : rien d'absent du corpus |

## Conclusion
Sans documents, le modèle produit une réponse longue, structurée et
**convaincante**, mais impossible à vérifier et en partie contredite
par notre corpus. C'est exactement ce que Jurideazor doit corriger :
retrouver le bon article, dans la bonne version, et le citer.