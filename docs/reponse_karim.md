# Réponse RAG – Cas Karim

- **Modèle :** openai/gpt-oss-120b
- **Date de génération :** 2026-12-04 21:00 Romance Standard Time
- **Source du raisonnement :** `chaine_karim()`
- **Appels LLM durant cette exécution :** 1
- **Cache utilisé :** Non

## Faits extraits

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

## Réponse

**a) Réponse courte**  
- **Faits rapportés** : Karim a été engagé le 1 mars 1995 sous contrat à durée déterminée (CDD) de 6 mois, poste déclaré « permanent », renouvelé plusieurs fois sans interruption, et la rupture a eu lieu le 1 juillet 1998 sans préavis déclaré. Aucun motif écrit n’a été fourni.  
- **Règles candidates** : article 12 (conditions de recours au CDD), article 14 (requalification éventuelle du CDD en CDI) et article 73‑5 (délai‑congé en cas de licenciement sans faute grave).  
- **Incertitudes** : la période de validité de l’article 14 ne peut être déterminée à partir des métadonnées ; la durée minimale du délai‑congé dépend d’accords ou conventions collectives qui ne figurent pas dans le corpus ; aucune preuve ne permet de conclure automatiquement à la requalification du CDD ni à la nature disciplinaire de la rupture.

---

**b) Explication simple**  

1. **Contrat à durée déterminée** – L’article 12 de la loi 90‑11 autorise le recours au CDD dans les cas explicitement prévus (remplacement, travaux non renouvelables, etc.). La version consolidée de cet article, mise à jour par l’ordonnance 96‑21, ajoute un **cinquième cas** : « les activités ou emplois à durée limitée ou temporaires par nature ».  
   - Au moment de l’embauche (1995) le texte applicable était celui en vigueur du 25 /04 /1990 au 10 /07 /1996 (voir article 12, version arabe et française).  
   - Au moment de la rupture (1998) le texte applicable est celui de l’ordonnance 96‑21 (JO n° 43 du 10 /07 /1996) qui reprend les mêmes cas et y ajoute le cinquième.

2. **Possibilité de requalification** – L’article 14 (édition arabe 1990, relue = true ; édition française 1997, relue = false) prévoit que « le contrat de travail conclu pour une durée déterminée en infraction aux dispositions de la présente loi est considéré comme un contrat de travail à durée indéterminée ».  
   - Le corpus ne permet pas de vérifier si les conditions d’infraction sont réunies (ex. dépassement du nombre maximal de renouvellements, durée totale excédant les limites légales).  
   - De plus, les métadonnées ne permettent pas d’établir avec certitude la période de validité de cet article 14.

3. **Délai‑congé** – L’article 73‑5 indique que le licenciement ouvre droit, pour le travailleur qui n’a pas commis de faute grave, à un délai‑congé dont la **durée minimale est fixée dans les accords ou conventions collectives**.  
   - Le corpus ne contient aucun accord ou convention collective ; la durée chiffrée ne peut donc pas être déterminée.  
   - La règle est donc conditionnelle : elle s’applique uniquement si les conditions (absence de faute grave et existence d’un accord fixant la durée) sont vérifiées, ce qui n’est pas le cas du corpus.

4. **Préavis** – Aucun préavis n’a été déclaré.

En l’absence de preuves supplémentaires (ex. contenu exact du contrat, existence d’accords collectifs, motif de la rupture), on ne peut pas conclure de façon définitive à la requalification du CDD en CDI ni chiffrer le délai‑congé.

---

**c) Articles cités et versions**

| Article | Texte source / JO | Langue / Édition | Période de validité (si disponible) | Contenu utile (résumé) | Limites de vérification |
|---------|-------------------|------------------|--------------------------------------|------------------------|--------------------------|
| **12** | loi 90‑11, JO n° 17 du 25/04/1990 | Arabe (édition non précisée) – FR (édition non précisée) | Début : 25/04/1990 – Fin : 10/07/1996 (intervalle indiqué) | Autorise le CDD dans les cas : travaux non renouvelables, remplacement temporaire, travaux périodiques discontinus, surcroît de travail ou motifs saisonniers. | Aucun texte autonome de l’ordonnance 96‑21 fourni séparément ; le contenu consolidé après modification (qui ajoute le 5ᵉ cas « activités ou emplois à durée limitée ou temporaires ») est disponible dans la chaîne. |
| **14** | (édition arabe) JO n° 17/1990, édition arabe (OCR) – (édition française) aucune référence JO | Arabe – édition 1990 – **relu = true** ; Français – édition 1997 – **relu = false** | **Métadonnées insuffisantes** pour établir la période de validité. | Prévoit que le CDD conclu en infraction aux dispositions légales est considéré comme CDI. | La version française n’est pas relue ; aucune confirmation d’équivalence entre les deux versions n’est fournie. |
| **73‑5** | loi 90‑11, texte disponible (pas de JO indiqué) | Français (édition unique) | Absence de date de validité dans le corpus (date non fournie). | « Le licenciement ouvre droit, pour le travailleur qui n’a pas commis de faute grave, à un délai‑congé dont la durée minimale est fixée dans les accords ou conventions collectives. » | La durée minimale ne peut pas être déterminée car les accords/conventions collectives ne sont pas présents dans le corpus. |
| **73‑2, 73‑3, 73‑4** | loi 90‑11 (en vigueur) | Français | En vigueur (pas de dates précises) | Procédures de licenciement, présomption d’abus, sanctions en cas de non‑respect des procédures. | Le corpus précise que ces articles ne doivent pas être appliqués automatiquement au cas Karim (absence de preuve de procédure violée). |

---

**d) Niveau de confiance et limites**  

- **Ce que le corpus permet d’affirmer** :  
  - Les dates d’embauche et de rupture, le type de contrat déclaré, la durée initiale, le caractère « permanent » du poste, la succession de renouvellements « plusieurs, sans interruption », et l’absence de préavis déclaré.  
  - L’existence des articles 12, 14 et 73‑5 ainsi que leurs contenus textuels tels que présentés ci‑dessus.  
  - L’ajout, par l’ordonnance 96‑21, d’un cinquième cas au texte consolidé de l’article 12.  

- **Ce que le corpus ne permet pas de trancher** :  
  - La période exacte de validité de l’article 14 (les métadonnées sont insuffisantes).  
  - Si les conditions d’infraction du CDD (nombre de renouvellements, durée totale, etc.) sont réunies ; donc aucune conclusion définitive sur une éventuelle requalification en CDI.  
  - La durée chiffrée du délai‑congé prévue par l’article 73‑5, faute de conventions ou accords collectifs dans le corpus.  
  - La nature disciplinaire ou non de la rupture, ainsi que l’existence d’un motif écrit.  
  - L’applicabilité concrète des articles 73‑2 à 73‑4 au cas de Karim, en l’absence de preuve de violation de procédure.  

En résumé, le corpus fournit les bases légales pertinentes mais, en raison d’informations manquantes ou de limites de vérification, il ne permet pas de conclure de façon définitive sur la requalification du CDD ni sur le montant ou la durée du délai‑congé.

## Conclusion issue de la chaîne de raisonnement

Le corpus permet d'identifier les dispositions candidates et de calculer l'anciennete, mais ne permet pas de fixer un delai-conge chiffre ni de conclure seul sur toutes les consequences de la rupture. Aucune reponse juridique non etayee n'est produite.

### Limite supplémentaire — Couverture historique des articles 14 et 73

Une vérification de `data/processed/versions.json` montre qu'aucune entrée historique structurée n'est disponible pour les articles 14, 73, 73-2, 73-3, 73-4 et 73-5.

Ces articles sont néanmoins présents dans le texte de base `data/processed/loi_90_11.txt`. Le système RAG peut donc retrouver leur contenu, mais le corpus ne fournit pas, via `versions.json`, les métadonnées nécessaires pour établir précisément leurs périodes de validité et vérifier leurs éventuelles modifications.

Cette limite est particulièrement importante pour le cas Karim, qui concerne les années 1995–1998. Il convient donc de distinguer la disponibilité du texte d'un article de la vérification historique de sa version applicable.

**Amélioration proposée :** compléter les métadonnées historiques de ces articles après vérification des textes officiels modificatifs, sans présumer qu'ils ont été modifiés.
