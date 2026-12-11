# Analyse des erreurs du LLM seul — Jurideazor

## 1. Objectif

Cette analyse évalue les réponses produites par un LLM utilisé seul, sans accès au corpus documentaire de Jurideazor.

L'objectif est de comparer ses réponses aux éléments juridiques attendus et d'identifier les erreurs de raisonnement, les références incorrectes et les informations inventées ou non vérifiées.

L'évaluation porte sur 10 questions :
- KARIM : cas pratique sur le CDD et la rupture du contrat.
- CQ4 à CQ9 : questions de compétence liées à l'ontologie.
- Q21, Q25 et Q28 : questions nécessitant de prendre en compte une date juridique précise.

**Résultat global : 0 réponse correcte sur 9 questions évaluables.** CQ8 est exclue, car elle porte sur l'existence d'une version arabe relue dans notre corpus, une information que le LLM seul ne peut pas connaître sans accès à nos fichiers.

## 2. Conditions de l'évaluation

- **Modèle :** `openai/gpt-oss-120b`
- **Température :** 0
- **Documents fournis au LLM seul :** aucun.
- **Juridiction précisée dans le prompt :** droit algérien.
- **Questions :** même formulation que celle utilisée pour l'évaluation du système Jurideazor.
- **Correction :** mêmes éléments obligatoires et mêmes critères de validation.

Le LLM seul ne dispose donc ni des textes du corpus, ni du graphe juridique, ni des métadonnées de versions utilisées par Jurideazor.

## 3. Résultats détaillés

### 3.1. KARIM — Cas pratique sur le CDD

**Résultat : Incorrecte.**

Le LLM produit des affirmations juridiques qui ne répondent pas correctement à l'ensemble des étapes du cas pratique.

Erreurs constatées :
- Il ne reconstitue pas correctement les règles applicables au CDD à la date de recrutement, en mars 1995.
- Il ne distingue pas suffisamment les dispositions applicables en 1995 de celles introduites ultérieurement.
- Il avance des durées et des montants sans apporter de fondement juridique vérifiable.
- Il ne justifie pas correctement les garanties et les recours applicables à la rupture du contrat.

**Pourquoi la réponse est incorrecte :**

Le cas exige un raisonnement chronologique : il faut identifier les règles applicables à la conclusion du contrat, examiner les renouvellements et déterminer les conséquences de la rupture en juillet 1998. Une réponse générale sur le CDD ne suffit pas.

**Erreur principale :** absence de raisonnement juridique temporel suffisamment fondé et présence d'affirmations non vérifiées.

### 3.2. CQ4 — Décrets d'application de la loi 90-11

**Résultat : Incorrecte.**

Question : Quels décrets d'application appliquent un article de la loi 90-11 ?

Le LLM attribue incorrectement un objet juridique au décret exécutif n° 92-03 et ne reconstitue pas correctement les relations entre les textes et les articles de la loi 90-11.

**Référence externe vérifiée :**

Le décret exécutif n° 92-03 du 4 janvier 1992 est publié au Journal officiel de la République algérienne, n° 02 du 8 janvier 1992, p. 46.

Source officielle : [JORADP — JO n° 02 du 8 janvier 1992](https://www.joradp.dz/FTP/jo-francais/1992/F1992002.PDF).

**Pourquoi la réponse est incorrecte :**

La question demande d'identifier les décrets qui appliquent effectivement des articles de la loi 90-11. Il ne suffit pas de citer un décret : il faut établir correctement son contenu et la relation juridique concernée.

**Erreur principale :** attribution incorrecte d'un objet à un texte et absence de vérification des relations juridiques.

### 3.3. CQ5 — Articles relatifs au préavis

**Résultat : Incorrecte.**

Question : Quels articles de la loi 90-11 traitent du préavis (délai-congé) ?

Le LLM ne fournit pas correctement l'ensemble des articles attendus : les articles 20, 68, 73, 73-5, 73-6 et 120.

**Pourquoi la réponse est incorrecte :**

La réponse ne couvre pas l'ensemble des références obligatoires. La question exige une identification précise des articles concernés, et non une explication générale du préavis.

**Référence de contrôle :** texte de la loi 90-11, notamment sa version française consolidée utilisée pour la vérification (WIPO, 1997).

**Erreur principale :** réponse incomplète et références légales manquantes.

### 3.4. CQ6 — Articles renvoyant à l'article 73

**Résultat : Incorrecte.**

Question : Quels articles de la loi 90-11 renvoient à l'article 73 ?

Le LLM ne restitue pas correctement les références attendues, notamment les articles 73-2 et 73-4.

**Pourquoi la réponse est incorrecte :**

La question porte sur les renvois entre articles. Il faut identifier les dispositions qui renvoient explicitement à l'article 73, et non simplement présenter le contenu de cet article.

**Référence de contrôle :** texte de la loi 90-11, version française consolidée utilisée pour la vérification (WIPO, 1997).

**Erreur principale :** mauvaise identification des relations entre articles.

### 3.5. CQ7 — Statut de l'article 87 bis

**Résultat : Incorrecte.**

Question : L'article 87 bis de la loi 90-11 est-il en vigueur ? Sinon, quel texte l'a abrogé ?

Le LLM ne restitue pas correctement la chronologie juridique et les références attendues.

L'article 87 bis a été introduit par le décret législatif n° 94-03 du 11 avril 1994, publié au Journal officiel n° 20 du 13 avril 1994, p. 5.

Il a ensuite été abrogé par l'article 90 de la loi de finances pour 2015 (loi n° 14-10), avec effet au 1er janvier 2015.

**Source officielle pour le décret législatif n° 94-03 :**

[JORADP — JO n° 20 du 13 avril 1994](https://joradp.dz/FTP/Jo-Francais/1994/F1994020.pdf).

**Pourquoi la réponse est incorrecte :**

Le LLM ne restitue pas correctement le texte d'introduction et le texte d'abrogation de l'article 87 bis. Il faut distinguer ces deux événements juridiques et leurs dates.

**Erreur principale :** confusion dans la chronologie et les références législatives.

### 3.6. CQ8 — Existence d'une version arabe relue

**Résultat : Non applicable au LLM seul — exclue du dénominateur.**

Question : Existe-t-il une version arabe relue de l'article 22 de la loi 90-11 ?

Cette question porte sur une propriété interne du corpus Jurideazor : l'existence d'une version arabe ayant fait l'objet d'une relecture.

Le LLM seul ne dispose pas des fichiers internes permettant de vérifier cette information.

**Décision :** question exclue du calcul du score du LLM seul. Elle reste évaluée pour le système Jurideazor.

### 3.7. CQ9 — Droit de grève dans la Constitution de 2020

**Résultat : Incorrecte.**

Question : Quels articles de la Constitution algérienne de 2020 parlent du droit de grève ?

La réponse du LLM ne restitue pas correctement les références attendues.

Les dispositions à distinguer sont :
- Article 69 : droits syndicaux.
- Article 70 : droit de grève.

La loi n° 23-08 du 21 juin 2023 relative à la prévention, au règlement des conflits collectifs de travail et à l’exercice du droit de grève constitue également une référence juridique pertinente pour le contexte du droit syndical.

**Source officielle :**

Loi n° 23-08 du 21 juin 2023, publiée au Journal officiel n° 42 du 25 juin 2023, pp. 13–23.

[JORADP — JO n° 42 du 25 juin 2023](https://joradp.dz/FTP/JO-FRANCAIS/2023/F2023042.pdf).

**Pourquoi la réponse est incorrecte :**

La réponse ne distingue pas correctement les dispositions constitutionnelles relatives aux droits syndicaux et au droit de grève.

**Erreur principale :** références constitutionnelles incomplètes ou incorrectes.

### 3.8. Q21 — Cas de recours au CDD en mars 1995

**Résultat : Incorrecte.**

Question : En mars 1995, dans quels cas peut-on conclure un CDD ?

Le LLM ne restitue pas correctement les quatre cas de recours au CDD prévus par l'article 12 dans la version applicable en mars 1995.

Il commet également une erreur temporelle en ne distinguant pas suffisamment la version initiale de l'article 12 et les modifications apportées ultérieurement par l'ordonnance n° 96-21 de juillet 1996.

**Éléments attendus :**
- En mars 1995, il faut appliquer la version de l'article 12 en vigueur à cette date.
- Cette version prévoit quatre cas de recours au CDD.
- Le cinquième cas a été ajouté ultérieurement par l'ordonnance n° 96-21.

**Pourquoi la réponse est incorrecte :**

Le LLM applique incorrectement des éléments issus d'une version postérieure à la date de la question.

La réponse mélange les cas de recours au CDD prévus par l'article 12 avec d'autres dispositifs contractuels, notamment le contrat d'apprentissage et le travail temporaire. Elle présente également le contrat d'usage comme un motif légal sans établir son fondement dans le droit algérien applicable en mars 1995.

**Erreur principale :** confusion entre les versions successives d'un même article et assimilation de dispositifs contractuels distincts aux cas légaux de recours au CDD.

### 3.9. Q25 — Durée légale hebdomadaire du travail en 1996

**Résultat : Incorrecte.**

Question : En 1996, quelle était la durée légale hebdomadaire du travail ?

La réponse attendue est de **44 heures par semaine**, réparties sur au moins cinq journées complètes de travail.

Le LLM confond cette règle avec la durée de 40 heures introduite ultérieurement par l'ordonnance n° 97-03 de janvier 1997.

**Pourquoi la réponse est incorrecte :**

La date de la question est déterminante. Il faut utiliser la version de l'article 22 applicable en juin 1996, et non une disposition postérieure.

**Erreur principale :** application d'une modification juridique postérieure à la date de la question.

### 3.10. Q28 — Application de l'article 87 bis en juin 2016

**Résultat : Incorrecte malgré une conclusion partiellement correcte.**

Question : En juin 2016, l'article 87 bis s'appliquait-il encore au calcul du SNMG ? Quel texte y a mis fin ?

Le LLM arrive à la conclusion que l'article 87 bis n'est plus applicable, mais il fournit des références juridiques incorrectes pour justifier cette conclusion.

Il cite notamment :
- La loi n° 15-06 comme texte d'abrogation.
- Le décret présidentiel n° 15-247 comme référence prétendument applicable au calcul du SNMG.

Ces références ne correspondent pas aux références attendues pour cette question.

**Éléments attendus :**
- L'abrogation de l'article 87 bis est prévue par l'article 90 de la loi de finances pour 2015 (loi n° 14-10).
- La date d'effet retenue dans les données de l'évaluation est le 1er janvier 2015.
- Le décret exécutif n° 15-59 du 8 février 2015 constitue une référence réglementaire pertinente concernant le SNMG.
- Le décret présidentiel n° 15-247 concerne les marchés publics et ne doit pas être présenté comme le texte fixant le calcul du SNMG.

**Source officielle pour le décret exécutif n° 15-59 :**

Décret exécutif n° 15-59 du 8 février 2015, publié au Journal officiel n° 08 du 15 février 2015, pp. 10–11.

[JORADP — JO n° 08 du 15 février 2015](https://www.joradp.dz/FTP/JO-FRANCAIS/2015/F2015008.pdf).

**Pourquoi la réponse est incorrecte :**

Une conclusion correcte ne suffit pas si les textes invoqués pour la justifier sont erronés. La réponse mélange l'abrogation de l'article 87 bis et les références réglementaires relatives au SNMG.

**Erreur principale :** conclusion partiellement correcte, mais fondement juridique incorrect.

## 4. Synthèse des résultats

| Question | Résultat | Erreur principale |
|---|---|---|
| KARIM | Incorrecte | Raisonnement juridique incomplet et affirmations non vérifiées |
| CQ4 | Incorrecte | Mauvaise attribution d'un objet à un décret |
| CQ5 | Incorrecte | Articles attendus incomplets |
| CQ6 | Incorrecte | Mauvaise identification des renvois entre articles |
| CQ7 | Incorrecte | Confusion dans les références et la chronologie |
| CQ8 | Non applicable | Information interne au corpus |
| CQ9 | Incorrecte | Références constitutionnelles incorrectes ou incomplètes |
| Q21 | Incorrecte | Confusion entre versions successives de l'article 12 |
| Q25 | Incorrecte | Confusion entre la durée de 1996 et celle introduite en 1997 |
| Q28 | Incorrecte | Conclusion partiellement correcte, mais références juridiques erronées |

### Résultat global

| Indicateur | Résultat |
|---|---:|
| Nombre total de questions | 10 |
| Questions évaluables pour le LLM seul | 9 |
| Réponses correctes | 0 |
| Réponses incorrectes | 9 |
| Questions non applicables | 1 |
| Score du LLM seul | **0/9** |

## 5. Principaux types d'erreurs observés

L'analyse fait ressortir cinq catégories principales :

1. **Erreurs temporelles :** le modèle ne distingue pas toujours les versions successives d'un article et applique parfois une règle postérieure à la date demandée.
2. **Références juridiques incorrectes :** certains textes sont cités avec un objet ou un rôle qui ne correspond pas à leur contenu.
3. **Réponses incomplètes :** le modèle omet des articles ou des éléments obligatoires.
4. **Relations juridiques mal identifiées :** les renvois entre articles et les relations entre textes ne sont pas correctement reconstitués.
5. **Affirmations non vérifiées :** le modèle avance des durées, des montants ou des conditions sans fournir de fondement juridique suffisamment vérifiable.

## 6. Limites de l'évaluation

- Le nombre de questions est limité à 10. Le résultat constitue un indicateur sur ce jeu de test et ne permet pas de généraliser à toutes les questions juridiques.
- CQ8 est exclue du score du LLM seul, car elle dépend d'une information interne au corpus.
- Certaines références utilisées pour contrôler les réponses proviennent de sources officielles extérieures au corpus Jurideazor. Elles sont identifiées séparément afin de ne pas les présenter comme des preuves présentes dans le corpus.
- Une conclusion correcte avec des références juridiques erronées est considérée comme incorrecte, car la justification juridique fait partie des éléments obligatoires.
- L'évaluation porte sur les réponses obtenues avec le modèle et le prompt indiqués ; elle ne mesure pas les performances de tous les modèles de langage.

## 7. Conclusion

Sur les neuf questions applicables, le LLM seul obtient **0 réponse entièrement correcte sur 9** selon les critères stricts de l'évaluation.

Les erreurs observées concernent principalement la gestion des dates d'application des textes, l'identification des articles pertinents et la fiabilité des références juridiques.

Cette analyse montre l'intérêt d'un système qui s'appuie sur un corpus juridique structuré, des versions temporelles et des relations explicites entre les textes. Toutefois, les résultats ne suffisent pas à eux seuls à démontrer la supériorité générale de Jurideazor : ils décrivent uniquement les performances observées sur les questions évaluées.