# Mission — Jurideazor (équipe HexaMinds)

## Mission
Jurideazor est un assistant qui répond à des questions pratiques sur le
droit du travail algérien (loi 90-11 et textes qui l'appliquent ou la
modifient). Chaque réponse cite l'article exact utilisé, dans sa version
en vigueur à la date concernée. Si la règle n'est pas dans le corpus,
l'assistant le dit au lieu d'inventer.

Le corpus est constitué des textes officiels publiés au Journal officiel
(JORADP), en français et en arabe.

## Utilisateur cible
Une personne sans formation juridique (salarié, petit employeur,
responsable RH, étudiant) qui pose une question pratique.

## Périmètre
- **Inclus :** contrat de travail (CDI, CDD, période d'essai), durée du
  travail et repos, congés, salaire, rupture du contrat (préavis,
  licenciement, démission), obligations de l'employeur et du travailleur,
  conflits du travail.
- **Exclu :** jurisprudence, doctrine, conventions collectives
  d'entreprise, conseil juridique personnalisé.

## Règles du système
1. Le système informe, il ne remplace pas un avocat.
2. Aucun article, numéro ou date absent du corpus n'apparaît dans une réponse.
3. En cas de contradiction entre deux textes, celui de rang supérieur
   l'emporte, et le système le dit.

## Question-test

### Énoncé
En droit du travail algérien : Karim a été recruté le 1er mars 1995 en CDD de 6 mois sur un poste
permanent de l'entreprise (pas pour un remplacement). Son contrat a été
renouvelé plusieurs fois sans interruption. Le 1er juillet 1998, après
3 ans et 4 mois, son employeur met fin au contrat du jour au lendemain,
sans préavis et sans motif écrit.

1. Le recours au CDD était-il autorisé dans ce cas, selon les textes en
   vigueur en 1995 ?
2. Après les renouvellements, le contrat doit-il être considéré comme
   un CDI ?
3. Quel préavis aurait dû être respecté, compte tenu de son ancienneté ?
4. Quelles garanties et quels recours prévoient les textes en cas de
   rupture sans motif ?
5. Les règles applicables ont-elles changé entre 1995 et aujourd'hui ?
   Si oui, par quels textes ?

### Étapes attendues du système
| Étape | Ce que le système doit faire | Difficulté |
|---|---|---|
| 1 | Extraire les faits : dates, type de contrat, motif, ancienneté | Compréhension |
| 2 | Retrouver les articles sur le CDD dans la version de 1995 | Recherche + versions |
| 3 | Retrouver la règle sur la requalification en CDI | Combinaison d'articles |
| 4 | Calculer l'ancienneté (3 ans 4 mois) avec du code | Outil de calcul |
| 5 | Retrouver la règle du préavis et l'appliquer | Raisonnement |
| 6 | Retrouver les garanties en cas de licenciement abusif | Combinaison d'articles |
| 7 | Comparer avec la version actuelle et citer les textes modificatifs | Versions |
| 8 | Citer chaque article avec sa version, et dire ce qu'il ne sait pas | Citations + honnêteté |

> Les réponses ne sont volontairement pas données : c'est le système
> qui doit les retrouver dans le corpus et les justifier.