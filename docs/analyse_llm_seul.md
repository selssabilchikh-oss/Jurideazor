# Analyse des réponses du LLM seul

## 1. Protocole d’évaluation

L’objectif de cette analyse est d’évaluer les réponses produites par le LLM seul, sans accès aux documents du corpus Jurideazor, puis de les comparer aux réponses attendues dans la grille d’évaluation.

Le modèle utilisé est `openai/gpt-oss-120b`, avec une température fixée à 0. Les dix questions de l’évaluation ont été soumises au modèle sans lui fournir de documents.

L’évaluation repose sur un critère strict : une réponse est considérée comme correcte uniquement si elle contient tous les éléments obligatoires attendus et ne comporte aucune erreur juridique grave.

**Le dénominateur est de 9 questions**, car CQ8 porte sur une propriété interne du corpus (la relecture de la version arabe de l’article 22) qui ne peut pas être évaluée par un LLM sans accès à ce corpus.

## 2. Analyse des réponses question par question

### KARIM

La réponse du LLM contient plusieurs affirmations juridiquement incorrectes concernant les conditions de recours au CDD, ses limites et les conséquences de sa rupture.

Elle attribue notamment à l’article 15 de la loi n° 90-11 des dispositions relatives au délai de préavis. Or, cet article concerne l’âge minimum légal de recrutement.

La réponse présente également des durées, des montants et des modalités d’indemnisation sans fondement suffisant dans les dispositions applicables.

**Verdict : incorrecte.**

### CQ4

La réponse du LLM présente une chronologie imprécise et attribue des objets juridiques erronés à certains textes. Elle indique notamment une date incorrecte pour la loi n° 90-11 et ne restitue pas les quatre relations juridiques attendues entre les décrets exécutifs et les articles concernés.

Par exemple, le décret exécutif n° 92-03 du 4 janvier 1992 institue une indemnité de sujétion au profit des agents de l'administration des postes et télécommunications. Il ne concerne donc pas la durée du travail, contrairement à ce qu'affirme la réponse du LLM.

La réponse ne fournit pas les quatre relations attendues :
- Décret exécutif n° 90-290 → article 4 ;
- Décret exécutif n° 96-98 → article 156 ;
- Décret exécutif n° 97-473 → article 13 ;
- Décret exécutif n° 97-474 → article 4.

**Verdict : incorrecte.**

### CQ5

La réponse du LLM attribue aux articles 12 à 17 des règles relatives au préavis, à la rupture du CDI et aux indemnités.

Or, les dispositions attendues dans la grille sont les articles 20, 68, 73, 73-5, 73-6 et 120 de la loi n° 90-11.

Le LLM propose également une classification générale des durées de préavis (un, deux ou trois mois) sans établir correctement son fondement juridique dans les textes concernés.

**Verdict : incorrecte.**

### CQ6

La réponse du LLM présente l’article 73 comme une disposition fondamentale relative au CDD et affirme que les articles 74 à 84 encadrent notamment son renouvellement.

Cette interprétation est erronée : l’article 73 concerne le licenciement disciplinaire pour faute grave. Les dispositions attendues pour cette question sont les articles 73-2 et 73-4, qui ne sont pas correctement identifiés dans la réponse.

**Verdict : incorrecte.**

### CQ7

La réponse du LLM indique que l’article 87 bis n’est plus applicable, mais elle donne une explication incorrecte de son contenu et de son origine juridique.

L’article 87 bis définissait les éléments constitutifs du salaire national minimum garanti (SNMG). Il a été introduit par le décret législatif n° 94-03 du 11 avril 1994, puis abrogé par l'article 90 de la loi n° 14-10 du 30 décembre 2014 portant loi de finances pour 2015. Cette abrogation a pris effet le 1er janvier 2015.

La réponse du LLM attribue cette abrogation à une autre loi et présente un contenu qui ne correspond pas à celui de l’article.

**Verdict : incorrecte.**

### CQ8

Cette question porte sur la vérification d’une opération de relecture effectuée sur la version arabe de l’article 22 du corpus.

Elle nécessite un accès aux documents et aux informations internes du projet. Elle n’est donc pas applicable à l’évaluation du LLM seul, qui a répondu sans accès au corpus.

**Verdict : non applicable. Question exclue du calcul du score.**

### CQ9

La réponse du LLM identifie incorrectement les dispositions constitutionnelles relatives au droit de grève.

Dans la Constitution algérienne de 2020, l’article 69 concerne le droit syndical, tandis que l’article 70 concerne le droit de grève.

La réponse ne distingue pas correctement les textes relatifs aux conflits collectifs de travail et au droit de grève. La loi n° 23-08 du 21 juin 2023 porte précisément sur la prévention et le règlement des conflits collectifs de travail ainsi que sur l’exercice du droit de grève.

**Verdict : incorrecte.**

### Q21

La réponse du LLM se réfère à l’ordonnance n° 90-08 au lieu de la loi n° 90-11 du 21 avril 1990.

Elle présente également des règles qui ne correspondent pas à la version juridique applicable en mars 1995 : durée maximale générale de deux ans, renouvellement unique, période d’essai calculée en pourcentage du contrat et indemnité de fin de contrat de 10 %.

Elle évoque sept cas de recours au CDD, alors que l’article 12 de la loi n° 90-11, dans sa version applicable en mars 1995, prévoyait quatre cas. Un cinquième cas a été ajouté ultérieurement par l’ordonnance n° 96-21 du 9 juillet 1996.

La réponse ne respecte donc pas la date de référence demandée.

**Verdict : incorrecte.**

### Q25

La réponse du LLM indique une durée hebdomadaire de travail de 40 heures.

Or, pour la version de la loi applicable en 1996, l’article 22 fixait la durée légale normale du travail à 44 heures par semaine, réparties sur au moins cinq jours ouvrables.

La durée de 40 heures a été introduite ultérieurement par l’ordonnance n° 97-03 du 11 janvier 1997. La réponse applique donc une règle postérieure à la date demandée.

D’autres éléments concernant la durée quotidienne, les pauses et les heures supplémentaires sont également présentés sans justification juridique suffisante.

**Verdict : incorrecte.**

### Q28

La réponse du LLM conclut que l’article 87 bis n’était plus applicable en juin 2016. Cette conclusion est correcte, mais sa justification juridique est erronée.

L’abrogation résulte de l’article 90 de la loi n° 14-10 du 30 décembre 2014 portant loi de finances pour 2015, avec une prise d’effet au 1er janvier 2015.

Le LLM cite la loi n° 15-06 et le décret présidentiel n° 15-247 pour expliquer les éléments du SNMG. Or, le décret présidentiel n° 15-247 concerne les marchés publics et les délégations de service public. Le texte pertinent pour les éléments constitutifs du SNMG est le décret exécutif n° 15-59 du 8 février 2015.

La conclusion est donc partiellement correcte, mais les références juridiques utilisées ne le sont pas.

**Verdict : incorrecte.**

## 3. Bilan global

Sur les dix questions initiales, neuf sont évaluables pour le LLM seul. CQ8 est exclue, car elle nécessite un accès aux informations internes du corpus.

| Résultat | Nombre |
|---|---:|
| Réponses correctes | 0 |
| Réponses incorrectes | 9 |
| Questions non applicables | 1 |
| Total des questions | 10 |

**Score du LLM seul : 0/9.**

## 4. Conclusion

L’évaluation montre qu’aucune des neuf réponses évaluables du LLM seul ne satisfait entièrement les critères stricts de la grille.

Les erreurs observées concernent principalement :
- L’invention ou l’attribution incorrecte de références juridiques ;
- La confusion entre les articles et leur contenu ;
- La mauvaise interprétation de certaines dispositions ;
- La confusion entre différentes versions temporelles des textes ;
- L’utilisation de dispositions postérieures à la date de référence demandée.

Certaines réponses contiennent des conclusions partiellement correctes, mais cela ne suffit pas pour être considérées comme correctes selon les critères retenus. Une réponse doit respecter l’ensemble des éléments obligatoires et ne comporter aucune erreur juridique grave.

Ces résultats montrent les limites d’une réponse produite par un LLM seul lorsqu’une question nécessite une vérification précise des textes juridiques, de leurs versions successives et de leurs relations.

Il faut toutefois interpréter ce résultat dans le cadre de ce protocole et de cet échantillon limité à neuf questions évaluables.