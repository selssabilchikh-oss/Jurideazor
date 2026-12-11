# Rapport final : parties de Nada

## 1. Question libre : le pipeline complet

### Objectif
L’objectif est de permettre à l’utilisateur de poser ses propres questions sur le droit du travail algérien, en français ou en arabe. Le système doit répondre en utilisant les articles de loi disponibles dans le corpus et refuser lorsqu’il ne trouve pas de règle adaptée.

### Les étapes
0. Date de référence : Le système choisit la date donnée par l’utilisateur, celle mentionnée dans la question ou, par défaut, la date du jour.
1. Recherche : Il cherche les 5 articles les plus pertinents. Si aucun article ne dépasse le seuil de similarité, il refuse de répondre sans faire appel à l’IA.
2. Version en vigueur : Il vérifie quelle version de chaque article était applicable à la date de référence.
3. Abrogation : Il élimine les articles qui ne sont plus en vigueur à cette date. S'il ne reste aucun article, il répond que les textes ne sont pas en vigueur à cette date, sans appeler le LLM.
4. Calculs en code : Si la question contient deux dates, le système calcule l'ancienneté directement avec le code. Il prend aussi en compte la hiérarchie des textes et les différences connues entre les versions arabe et française.
5. Génération de la réponse : Le LLM reçoit uniquement les articles sélectionnés et prépare une réponse en JSON avec une explication, des citations, un niveau de confiance et les limites. Si le JSON n'est pas lisible, le système donne une réponse avec une confiance faible. Les réponses sont aussi mises en cache.
6. Vérification : Après la génération, le système vérifie les citations pour s'assurer que les articles existent, qu'ils ont été envoyés au LLM et qu'ils ne sont pas abrogés à la date de référence. Les citations incorrectes sont supprimées.
7. Trace : Le système enregistre le résultat de chaque étape pour permettre à l'interface d'afficher le déroulement du traitement.

### Pourquoi on a choisi cette méthode ?
- On refuse avant d'appeler le LLM pour éviter les réponses inventées.
- On vérifie les versions des articles pour utiliser les bons textes selon la date.
- On fait les calculs avec le code parce que c'est plus précis que de demander au LLM.
- On vérifie les citations après la réponse pour limiter les erreurs.
- On utilise le format JSON pour organiser la réponse et faciliter sa vérification.

### Les limites
- Le système ne remplace pas un avocat et ne peut pas prévoir les décisions des juges.
- Il dépend des informations disponibles dans le corpus.
- Une question mal formulée peut être refusée même si la règle existe.
- Si l'utilisateur donne seulement une année, le système prend la version du 1er juin de cette année.
- Si plusieurs dates sont présentes, une seule est utilisée comme date de référence.
- Si aucune date n'est précisée, le système répond selon le droit actuel.

## 2. Le vérificateur des citations

### Objectif
Le vérificateur sert à contrôler les citations après la génération de la réponse par le LLM. Son rôle est d'éviter que le système affiche des articles inexistants, non transmis au LLM ou abrogés.

### Comment ça fonctionne ?
Pour chaque article cité, le système effectue quatre vérifications :

1. Existence : Il vérifie que l'article existe bien dans le graphe juridique.
2. Envoyé au LLM : Il vérifie que cet article faisait partie des textes transmis au modèle dans le prompt.
3. Version datée : Il vérifie si une version de l'article est connue à la date de référence.
4. Abrogation : Il vérifie que l'article n'était pas abrogé à cette date.

Si une citation échoue aux contrôles 1, 2 ou 4, elle est rejetée. Si la version datée n'est pas disponible, la citation est conservée, mais le système ajoute une remarque dans les limites.

Il vérifie aussi les articles mentionnés directement dans le texte de la réponse, même s'ils ne figurent pas dans la liste des citations, et les signale dans les limites de la réponse.

### Pourquoi on a choisi cette méthode ?
- On fait la vérification avec le code et non avec un autre appel au LLM pour éviter de reproduire les mêmes erreurs.
- On préfère supprimer une mauvaise citation plutôt que de la remplacer par un article qu'on n'a pas vérifié.
- On garde les citations rejetées pour pouvoir les analyser pendant l'évaluation.
- On vérifie aussi le contenu de la réponse pour détecter les articles mentionnés sans être cités.

### Les limites
- Le vérificateur contrôle la validité des articles, mais pas si l'explication juridique du LLM est correcte.
- Une citation rejetée est supprimée de la liste, mais le texte de la réponse n'est pas automatiquement corrigé.
- La détection des articles repose sur des expressions régulières, donc certaines formulations peuvent ne pas être détectées.
- Le contrôle dans le texte concerne uniquement les articles de la loi 90-11. Les autres textes juridiques ne sont pas vérifiés de la même manière.

## 3. Les versions des articles (exemple : art. 8)

### Objectif
L'objectif est de permettre au système de retrouver la bonne version d'un article selon la date des faits. C'est important parce que la loi 90-11 a connu plusieurs modifications depuis sa publication en 1990.

### Comment ça fonctionne ?
Les différentes versions sont enregistrées dans le fichier `versions.json`, en français et en arabe. Chaque version contient trois dates :
- Date du texte : date de signature du texte.
- Date de début : date de publication au Journal officiel, sauf disposition contraire du texte (convention validée par l'enseignant).
- Date de fin : date à laquelle la version cesse de s'appliquer, avec la valeur `null` si elle est toujours en vigueur.

Le système utilise deux fonctions : `version_en_vigueur()` pour trouver la version applicable et `est_abroge()` pour savoir si un article est abrogé et par quel texte.

### Exemple : l'article 8 de l'ordonnance 97-03
En étudiant l'ordonnance 97-03, on a remarqué que les visas mentionnent plusieurs articles de la loi 90-11, mais cela ne veut pas dire qu'ils sont tous modifiés.

Après avoir vérifié les articles du dispositif, on a constaté que l'article 8 abroge uniquement les articles 22 à 26. On a donc enregistré cette abrogation dans le graphe, sans considérer l'article 157 comme modifié.

Par exemple, en 1996, l'article 22 prévoyait 44 heures. À partir du 12 mars 1997, il est considéré comme abrogé, car l'ordonnance, publiée le 12/01/1997, prévoit dans son art. 9 une entrée en vigueur deux mois après.

### Pourquoi on a choisi cette méthode ?
- On utilise la date d'entrée en vigueur parce que c'est à partir de cette date que la règle devient applicable.
- On relie l'abrogation à l'article précis du texte pour connaître sa source exacte.
- On étudie le dispositif et pas seulement les visas, car les visas peuvent simplement citer des articles sans les modifier.

### Les limites
- Seuls 5 articles disposent de versions datées. Pour les autres, le système utilise le texte présent dans `articles.json` et signale l'absence de date.
- Les versions de 1996 des articles 12 et 13 ont été reconstituées à partir du texte de 1990 et de l'ordonnance 96-21.
- D'autres lois de finances ont pu modifier la loi 90-11 sans que cela apparaisse dans leur titre. Seule celle de 2015 a été vérifiée.

## 4. La date lue dans la question

### Objectif
L'objectif est de récupérer la date des faits directement à partir de la question de l'utilisateur. Comme ça, le système peut choisir la bonne version de la loi au lieu de toujours utiliser le droit actuel.

### Comment ça fonctionne ?
Le système choisit la date selon cet ordre :
1. La date donnée en paramètre.
2. Sinon, la date mentionnée dans la question.
3. Si aucune date n'est trouvée, il utilise la date du jour et le signale dans les limites.

Pour reconnaître les dates, il utilise la fonction `analyser_date_question()` :
- Date complète : par exemple 01/03/1995 ou 1er mars 1995.
- Mois et année : par exemple mars 1995, le système prend le premier jour du mois.
- Année seule : par exemple « en 1996 » ou « في سنة 1996 », il prend le 1er juin de cette année.

Il ignore aussi les dates qui correspondent aux textes juridiques, comme la date de signature d'une loi ou d'une ordonnance. Si plusieurs dates complètes sont présentes, la dernière sert de date de référence et les deux premières peuvent servir au calcul de l'ancienneté.

### Pourquoi on a choisi cette méthode ?
- On utilise les expressions régulières plutôt que le LLM pour avoir une détection précise et toujours le même résultat.
- On prend le 1er juin quand seule l'année est indiquée, selon la convention utilisée dans les tests.
- On ignore les dates des lois pour ne pas les confondre avec les dates des faits.
- On indique à l'utilisateur quelle date a été choisie pour plus de transparence.

### Les limites
- Si seule l'année est donnée, le système prend le 1er juin, ce qui peut donner une version différente si la loi a changé pendant cette année.
- Si plusieurs dates sont présentes, une seule sert à choisir la version des articles.
- En arabe, le système reconnaît le mois avec l'année et l'année seule, mais pas toutes les formes de dates complètes.
- Les expressions comme « l'année dernière » ou « il y a trois ans » ne sont pas reconnues. Dans ce cas, il utilise la date du jour.

## 5. Évaluation du raisonnement

### Objectif
L'objectif est de vérifier si le système complet raisonne mieux qu'un LLM utilisé seul. On a posé les mêmes questions aux deux et on a comparé leurs réponses avec une grille fixée à l'avance.

### Méthode
- Questions : 10 questions (le cas de Karim, CQ4 à CQ9, Q21, Q25 et Q28), qui touchent aux versions des articles, aux abrogations, aux relations entre textes et au calcul des durées.
- Deux conditions : le système complet (recherche, versions, graphe, vérificateur) et le même LLM seul, sans accès au corpus. Le LLM seul est jugé sur 9 questions : CQ8 porte sur une version relue dans notre corpus, il ne peut donc pas y répondre.
- Grille : pour chaque question, la grille (`docs/grille_evaluation.md`) fixe les éléments obligatoires et les erreurs graves. Une réponse est correcte seulement si tous les éléments obligatoires sont présents et qu'elle ne contient aucune erreur grave.
- Correction : deux correctrices (Selssabil et Nada) ont noté les 19 réponses chacune de leur côté, sans voir les notes de l'autre. On a ensuite comparé les jugements, discuté les désaccords en relisant le texte des réponses et noté la décision finale. Les deux correctrices ont utilisé une pré-correction assistée par l'IA (Claude pour Selssabil, ChatGPT pour Nada), qu'elles ont relue et validée.

### Résultats

| Condition | Réponses correctes |
|---|---|
| Système complet | **8 / 10** |
| LLM seul | **0 / 9** |

Accord entre les deux correctrices avant discussion : **17 / 19**. Les deux désaccords concernaient le système (Karim et CQ7). Après relecture du texte des réponses, on a retenu « non » pour les deux. Le détail des jugements est dans `docs/evaluation_raisonnement.md` et `eval/resultats/correction_raisonnement.json`.

Le système donne la bonne réponse dans la majorité des cas, alors que le LLM seul n'en réussit aucune : il connaît le sujet en général, mais il se trompe sur les références, les versions et les dates.

### Analyse des erreurs

**Erreurs du système (2 réponses sur 10)**
- Karim : la réponse conclut directement que « le contrat doit être requalifié en CDI ». La grille demande de présenter l'article 14 comme une disposition possible, sans conclusion automatique, car la requalification dépend des faits et du juge.
- CQ7 : le système trouve que l'article 87 bis n'est plus en vigueur et cite la LF 2015, art. 90, mais il indique la date d'entrée en vigueur comme « non indiquée ». Ses preuves viennent de la relation du graphe, qui donne seulement la date de publication (30/12/2014). Pour Q28, la date du 01/01/2015 vient des versions datées : les deux sources ne donnent pas la même date.

**Erreurs du LLM seul (9 réponses sur 9)**
- Références inventées : il cite la « loi n° 18-05 de 2018 » (CQ7) et la « loi n° 15-06 de 2015 » (Q28) pour l'abrogation de l'article 87 bis, et une liste de décrets qui n'existent pas (CQ4).
- Mauvaise version de la loi : pour 1996, il donne 40 h, la durée actuelle, au lieu de 44 h (Q25). Pour mars 1995, il donne 7 cas de CDD au lieu des 4 cas de l'article 12 (Q21).
- Pas de limites : il présente comme certaines des informations qu'il ne peut pas prouver (CQ9).

**Pourquoi le système fait mieux**
- Les versions datées et les abrogations du graphe lui donnent le texte applicable à la date de la question.
- Le vérificateur supprime les citations d'articles inexistants, non envoyés ou abrogés.
- Il signale ce qu'il ne sait pas au lieu d'inventer une réponse.

### Les limites
- Peu de questions : avec 10 questions, le résultat donne une tendance, pas une mesure statistique précise.
- Correction pas à l'aveugle : on reconnaît la réponse du système grâce à son format (a, b, c, d), ce qui peut influencer la note.
- Correctrices de l'équipe : les deux correctrices ont participé au projet, elles ne sont donc pas totalement neutres.
- Comparaison avec un LLM sans documents : le LLM seul n'a pas accès au corpus, donc l'écart montre surtout l'apport des données et des contrôles, pas une différence entre deux modèles.
- Une seule exécution : chaque question a été posée une fois, alors que la réponse d'un LLM peut changer d'un appel à l'autre.
- Grille stricte : une réponse est jugée incorrecte dès qu'un seul élément obligatoire manque, même si le reste est juste (CQ7).
- Correction assistée par l'IA : les deux pré-corrections ont été faites avec l'aide d'un LLM, ce qui réduit l'indépendance de la correction, même si chaque décision a été relue et validée.