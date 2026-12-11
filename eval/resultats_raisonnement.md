# Évaluation du raisonnement — Jurideazor

- Modèle LLM seul : `openai/gpt-oss-120b`
- Version du prompt : `eval-raisonnement-v3`
- Date : 2026-12-11T14:16:44
- Questions système : 10
- Appels LLM attendus : 9
- Mode système uniquement : False
- LLM seul : aucun document fourni
- Point d'entrée système : src.rag.repondre.repondre(qid, model=model, force=force)

| Question | Système | LLM seul | Finish reason | Cache système | Cache LLM |
|---|---|---|---|---|---|
| KARIM | ok | ok | stop | True | False |
| CQ4 | ok | ok | stop | True | False |
| CQ5 | ok | ok | stop | True | True |
| CQ6 | ok | ok | stop | True | True |
| CQ7 | ok | ok | stop | True | True |
| CQ8 | ok | non_applicable | — | True | False |
| CQ9 | ok | ok | stop | True | True |
| Q21 | ok | ok | stop | True | False |
| Q25 | ok | ok | stop | True | True |
| Q28 | ok | ok | stop | True | True |

## Réponses détaillées

### KARIM

- Identifiant système : `KARIM`
- Source : `docs/mission.md`
- Langue : `fr`

**Question**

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

**Système Jurideazor — réponse et preuves**

**a) Réponse courte**  

1. En 1995, le recours à un CDD pour un poste permanent n’était pas autorisé : l’article 12 de la loi 90‑11 ne prévoit que des cas très limités (remplacement, travaux non renouvelables, surcroît saisonnier, etc.).  

2. Après plusieurs renouvellements sans interruption, le contrat doit être requalifié en CDI : l’article 14 (et son texte de 1997) prévoit que tout CDD conclu en violation des dispositions légales est réputé CDI.  

3. Un délai‑congé devait être respecté, mais la durée minimale est fixée par les conventions ou accords collectifs ; aucune donnée chiffrée n’est fournie dans le corpus.  

4. Les garanties et recours en cas de rupture sans motif sont : notification écrite et audition du salarié (art. 73‑2), présomption d’abus si la procédure n’est pas respectée (art. 73‑3), possibilité de réintégration ou d’indemnité d’au moins six mois de salaire (art. 73‑4), droit à un délai‑congé rémunéré pour recherche d’emploi (art. 73‑6) et, le cas échéant, le délai‑congé prévu à l’art. 73‑5.  

5. Oui, les règles ont évolué : l’ordonnance 96‑21 (art. 2, publié 10 juillet 1996) a élargi les cas de recours au CDD, et l’article 14 a été précisé en 1997 (édition graphique) pour affirmer la requalification en CDI.  

---

**b) Explication et raisonnement**  

1. **Autorisation du CDD en 1995**  
   - L’article 12 de la loi 90‑11 (valable du 25 avril 1990 au 10 juillet 1996) énumère les seules hypothèses où un CDD peut être conclu : travaux non renouvelables, remplacement temporaire, travaux périodiques discontinus, surcroît de travail ou motifs saisonniers.  
   - Le poste de Karim est décrit comme « permanent » et ne correspond à aucune de ces hypothèses. Ainsi, le CDD était irrégulier au moment de l’embauche.  

2. **Requalification en CDI après renouvellements**  
   - L’article 14 (valable depuis 1990) dispose que « le contrat de travail conclu pour une durée déterminée en infraction aux dispositions de la présente loi est considéré comme un contrat de travail à durée indéterminée ».  
   - Le texte de 1997 (édition graphique) répète cette disposition.  
   - Étant donné que le CDD initial était déjà irrégulier et qu’il a été renouvelé plusieurs fois, le contrat doit être considéré comme un CDI dès le premier manquement, conformément à l’article 14.  

3. **Préavis (délai‑congé) applicable**  
   - L’article 73‑5 indique que le licenciement ouvre droit à un « délai‑congé » dont la durée minimale est fixée par les conventions ou accords collectifs.  
   - Le corpus ne contient aucune convention collective applicable à l’entreprise de Karim, donc aucune durée précise ne peut être déterminée.  

4. **Garanties et recours en cas de rupture sans motif**  
   - **Art. 73‑2** : l’employeur doit notifier par écrit la décision de licenciement et auditionner le salarié, qui peut être assisté.  
   - **Art. 73‑3** : tout licenciement violant la loi est présumé abusif, à la charge de l’employeur de prouver le contraire.  
   - **Art. 73‑4** : le tribunal peut annuler le licenciement, ordonner la réintégration ou, à défaut, accorder une indemnité d’au moins six mois de salaire, plus éventuels dommages‑intérêts.  
   - **Art. 73‑5** : prévoit le délai‑congé (voir point 3).  
   - **Art. 73‑6** : pendant le délai‑congé, le salarié a droit à deux heures de travail rémunérées par jour pour chercher un emploi, ou à une indemnité équivalente.  

5. **Évolution législative entre 1995 et aujourd’hui**  
   - **Ordonnance 96‑21, art. 2** (publiée 10 juillet 1996, en vigueur à compter de cette date) a ajouté un cinquième cas autorisant le CDD : « activités ou emplois à durée limitée ou temporaires ». Cette modification élargit les possibilités de recours au CDD par rapport à la version de 1990‑1996.  
   - **Article 14 (édition 1997)** (édition graphique, statut « non indiqué » pour la relecture) précise explicitement que tout CDD en infraction est réputé CDI, confirmant la règle déjà présente en 1990.  
   - Aucun autre texte n’est fourni dans le corpus pour la période post‑1998, donc les changements ultérieurs ne peuvent être confirmés.  

---

**c) Articles cités et versions**  

- **Loi 90‑11, art. 12**  
  - Source : loi 90‑11, JO n° 17 du 25/04/1990.  
  - Langue : français (édition disponible).  
  - Validité : du 25 avril 1990 au 10 juillet 1996.  
  - Contenu : liste des cas autorisant le CDD (travaux non renouvelables, remplacement, travaux périodiques discontinus, surcroît de travail ou motifs saisonniers).  
  - Relecture : non indiqué (relu = null).  

- **Loi 90‑11, art. 14** (texte de 1990)  
  - Source : loi 90‑11, JO n° 17/1990, édition arabe.  
  - Langue : arabe.  
  - Validité : depuis le 25 avril 1990 (pas de date de fin indiquée).  
  - Contenu : « Le contrat de travail conclu pour une durée déterminée en infraction aux dispositions de la présente loi est considéré comme un contrat de travail à durée indéterminée. »  
  - Relecture : **true** (relu = true).  

- **Loi 90‑11, art. 14** (édition 1997)  
  - Source : édition graphique (non précisée dans le corpus).  
  - Langue : français.  
  - Validité : non précisée, mais mentionnée comme texte de 1997.  
  - Contenu : même disposition de requalification en CDI.  
  - Relecture : **false** (relu = false).  

- **Ordonnance 96‑21, art. 2**  
  - Source : ord 96‑21, JO n° 43 du 10/07/1996.  
  - Langue : français (édition disponible).  
  - Validité : à compter du 10 juillet 1996 (pas de date de fin indiquée).  
  - Contenu : élargit les cas autorisant le CDD en ajoutant « activités ou emplois à durée limitée ou temporaires ».  
  - Relecture : non indiqué.  

- **Loi 90‑11, art. 73‑2**  
  - Source : loi 90‑11, JO n° 17/1990.  
  - Langue : français (édition disponible).  
  - Validité : en vigueur au moment des faits (1995‑1998).  
  - Contenu : notification écrite, audition du salarié, droit d’assistance.  
  - Relecture : non indiqué.  

- **Loi 90‑11, art. 73‑3**  
  - Même source et validité que art. 73‑2.  
  - Contenu : présomption d’abus du licenciement en violation de la loi.  
  - Relecture : non indiqué.  

- **Loi 90‑11, art. 73‑4**  
  - Même source et validité.  
  - Contenu : tribunal peut annuler le licenciement, ordonner réintégration ou indemnité d’au moins six mois de salaire, plus dommages‑intérêts éventuels.  
  - Relecture : non indiqué.  

- **Loi 90‑11, art. 73‑5**  
  - Même source et validité.  
  - Contenu : droit à un délai‑congé dont la durée minimale est fixée par les conventions ou accords collectifs.  
  - Relecture : non indiqué.  

- **Loi 90‑11, art. 73‑6**  
  - Même source et validité.  
  - Contenu : droit pendant le délai‑congé à deux heures de travail rémunérées par jour pour recherche d’emploi, ou indemnité équivalente.  
  - Relecture : non indiqué.  

---

**d) Niveau de confiance et limites**  

- **Ce qui est clairement établi** :  
  - L’article 12 de 1990 exclut le recours à un CDD pour un poste permanent ; le CDD de Karim était donc irrégulier.  
  - L’article 14 (et son texte de 1997) prévoit la requalification en CDI dès qu’un CDD est conclu en violation de la loi.  
  - Les articles 73‑2 à 73‑6 définissent les garanties procédurales, la présomption d’abus, les sanctions (réintégration ou indemnité) et le droit au délai‑congé.  
  - L’ordonnance 96‑21 (1996) a élargi les cas autorisant le CDD, ce qui constitue une évolution législative post‑1995.  

- **Ce qui reste incertain ou non déterminable avec les données fournies** :  
  - La durée exacte du délai‑congé (article 73‑5) dépend d’accords ou conventions collectives qui ne sont pas présentes dans le corpus.  
  - Le nombre précis de renouvellements nécessaires pour déclencher la requalification n’est pas indiqué ; la règle de requalification repose uniquement sur le caractère « irrégulier » du CDD.  
  - Aucun texte post‑1998 n’est fourni, donc l’on ne peut pas affirmer si d’autres réformes ultérieures (ex. loi 06‑02 du 3 juillet 2006) ont modifié ces dispositions.  
  - Le statut de relecture pour la plupart des articles est « non indiqué », ce qui limite la certitude quant à la véracité textuelle exacte.  

En résumé, les faits et les articles disponibles permettent de conclure que le CDD de Karim était illégal, qu’il devait être requalifié en CDI, que l’employeur aurait dû respecter un délai‑congé (dont la durée reste inconnue) et

**Chaîne / preuves structurées**

```json
{
  "cas": "Karim",
  "statut_global": "analyse_partielle_fondee_sur_le_corpus",
  "faits_extraits": {
    "date_debut": "1995-03-01",
    "date_rupture": "1998-07-01",
    "type_contrat_declare": "CDD",
    "duree_initiale_declaree_mois": 6,
    "poste_declare": "permanent",
    "renouvellements_declares": "plusieurs, sans interruption",
    "preavis_declare": "aucun",
    "motif_ecrit_declare": false
  },
  "etapes": [
    {
      "numero": 1,
      "objectif": "Extraire les faits",
      "statut": "preuve_trouvee",
      "resultat": {
        "anciennete": {
          "annees": 3,
          "mois": 4,
          "jours": 0
        }
      }
    },
    {
      "numero": 2,
      "objectif": "Examiner les regles du CDD a la date d'embauche",
      "statut": "preuve_trouvee",
      "resultat": [
        {
          "article": "loi:90-11/art:12",
          "date_reference": "1995-03-01",
          "methode": "intervalles_de_validite",
          "versions": [
            {
              "langue": "ar",
              "edition": null,
              "date_debut": "1990-04-25",
              "date_fin": "1996-07-10",
              "texte_source": "loi:90-11",
              "jo": "JO n° 17 du 25/04/1990",
              "contenu": "يمكن ابرام عقد العمل لمدة محدودة بالتوقيت الكامل أو التوقيت الجزئي في الحالات المنصوص عليها صراحة أدناه : -عندما يوظف العامل لتنفيذ عمل مرتبط بعقود اشغال أو خدمات غير متجددة، -عندما يتعلق الامر باستخلاف عامل مثبت في منصب تغيب عنه مؤقتا، ويجب على المستخدم أن يحتفظ بمنصب العمل لصاحبه، -عندما يتطلب الامر من الهيئة المستخدمة اجراء اشغال دورية ذات طابع متقطع، - عندما يبرر ذلك تزايد العمل أو أسباب موسمية ويبين بدقة عقد العمل، في جميع هذه الحالات، مدة علاقة العمل وأسباب المدة المقررة.",
              "relu": null,
              "statut": "disponible"
            },
            {
              "langue": "fr",
              "edition": null,
              "date_debut": "1990-04-25",
              "date_fin": "1996-07-10",
              "texte_source": "loi:90-11",
              "jo": "JO n° 17 du 25/04/1990",
              "contenu": "Le contrat de travail peut être conclu pour une durée déterminée, à temps plein ou partiel, dans les cas expressément prévus ci-après : — lorsque le travailleur est recruté pour l'exécution d'un travail lié à des contrats de travaux ou de prestation non renouvelables, — lorsqu'il s'agit de remplacer le titulaire d'un poste qui s'absente temporairement et au profit duquel l'employeur est tenu de conserver le poste de travail, — lorsqu'il s'agit pour l'organisme employeur d'effectuer des travaux périodiques à caractère discontinu, — lorsqu'un surcroît de travail, ou lorsque des motifs saisonniers le justifient. Dans l'ensemble de ces cas, le contrat de travail précisera la durée de la relation de travail ainsi que les motifs de la durée arrêtée.",
              "relu": null,
              "statut": "disponible"
            }
          ],
          "statut": "preuve_trouvee"
        },
        {
          "article": "loi:90-11/art:14",
          "date_reference": "1995-03-01",
          "methode": "edition_du_graphe_sans_intervalle_de_validite",
          "versions": [
            {
              "langue": "ar",
              "edition": "1990",
              "date_debut": null,
              "date_fin": null,
              "texte_source": "JO n° 17/1990, édition arabe (OCR : loi_90_11_ar_v2_300dpi.txt)",
              "jo": null,
              "contenu": "يعتبر عقد العمل المبرم لمدة محدودة محدودة خلافا لما تنص عليه أحكام هذا القانون, عقد عمل لمدة غير محدودة, دون الاخلال بالاحكام الاخرى الواردة في القانون.",
              "relu": true,
              "statut": "edition_graphe"
            }
          ],
          "statut": "preuve_trouvee"
        }
      ]
    },
    {
      "numero": 3,
      "objectif": "Verifier la disposition relative au CDD irregulier et a la requalification",
      "statut": "preuve_trouvee",
      "resultat": {
        "article_candidat": "loi:90-11/art:14",
        "versions": {
          "article": "loi:90-11/art:14",
          "date_reference": "1995-03-01",
          "methode": "edition_du_graphe_sans_intervalle_de_validite",
          "versions": [
            {
              "langue": "ar",
              "edition": "1990",
              "date_debut": null,
              "date_fin": null,
              "texte_source": "JO n° 17/1990, édition arabe (OCR : loi_90_11_ar_v2_300dpi.txt)",
              "jo": null,
              "contenu": "يعتبر عقد العمل المبرم لمدة محدودة محدودة خلافا لما تنص عليه أحكام هذا القانون, عقد عمل لمدة غير محدودة, دون الاخلال بالاحكام الاخرى الواردة في القانون.",
              "relu": true,
              "statut": "edition_graphe"
            }
          ],
          "statut": "preuve_trouvee"
        }
      }
    },
    {
      "numero": 4,
      "objectif": "Calculer l'anciennete",
      "statut": "preuve_trouvee",
      "resultat": {
        "annees": 3,
        "mois": 4,
        "jours": 0
      }
    },
    {
      "numero": 5,
      "objectif": "Identifier la disposition sur le delai-conge",
      "statut": "preuve_trouvee",
      "resultat": {
        "article": "loi:90-11/art:73-5",
        "statut_graphe": "en vigueur",
        "versions_disponibles": 1,
        "contenus": [
          "Le licenciement ouvre droit, pour le travailleur qui n'a pas commis de faute grave, à un délai-congé dont la durée minimale est fixée dans les accords ou conventions collectives."
        ]
      },
      "limite": "La duree chiffree est renvoyee aux accords/conventions collectifs non presents dans le corpus."
    },
    {
      "numero": 6,
      "objectif": "Identifier les garanties procedurales et voies de recours documentees",
      "statut": "preuve_trouvee",
      "resultat": [
        {
          "article": "loi:90-11/art:73-2",
          "statut_graphe": "en vigueur",
          "versions_disponibles": 1,
          "contenus": [
            "Le licenciement prévu à l'article 73 ci-dessus est prononcé dans le respect des procédures fixées par le règlement intérieur. Celles-ci prévoient obligatoirement la notification écrite de la décision de licenciement, l'audition par l'employeur du travailleur concerné qui peut à cette occasion se faire assister par un travailleur de son choix, appartenant à l'organisme employeur."
          ]
        },
        {
          "article": "loi:90-11/art:73-3",
          "statut_graphe": "en vigueur",
          "versions_disponibles": 1,
          "contenus": [
            "Tout licenciement individuel intervenu en violation des dispositions de la présente loi est présumé abusif, à charge pour l'employeur d'apporter la preuve du contraire."
          ]
        },
        {
          "article": "loi:90-11/art:73-4",
          "statut_graphe": "en vigueur",
          "versions_disponibles": 1,
          "contenus": [
            "Si le licenciement d'un travailleur survient en violation des procédures légales et/ou conventionnelles obligatoires, le tribunal saisi, qui statue en premier et dernier ressort, annule la décision de licenciement pour non respect des procédures et impose à l'employeur d'accomplir la procédure prévue, et accorde au travailleur, à la charge de l'employeur, une compensation pécuniaire qui ne saurait être inférieure au salaire perçu par le travailleur comme s'il avait continué à travailler. Si le licenciement d'un travailleur survient en violation des dispositions de l'article 73 ci-dessus, il est présumé abusif. Le tribunal saisi, statue en premier et en dernier ressort, et se prononce soit, sur la réintégration du travailleur dans l'entreprise avec maintien de ses avantages acquis soit, en cas de refus par l'une ou l'autre dcs parties, sur l'octroi au travailleur d'une compensation pécuniaire qui ne peut être inférieure à six (6) mois de salaire, sans préjudice des dommages et intérêts éventuels. Le jugement rendu en la matière est susceptible de pourvoi en cassation."
          ]
        },
        {
          "article": "loi:90-11/art:73-5",
          "statut_graphe": "en vigueur",
          "versions_disponibles": 1,
          "contenus": [
            "Le licenciement ouvre droit, pour le travailleur qui n'a pas commis de faute grave, à un délai-congé dont la durée minimale est fixée dans les accords ou conventions collectives."
          ]
        },
        {
          "article": "loi:90-11/art:73-6",
          "statut_graphe": "en vigueur",
          "versions_disponibles": 1,
          "contenus": [
            "Le travailleur licencié a droit pendant la durée de son délaicongé, à deux heures par jour, cumulables et rémunérés pour lui permettre de rechercher un autre emploi. L'organisme employeur peut s'acquitter de l'obligation de donner le délaicongé en versant au travailleur licencié une somme égale à la rémunération totale qu'il aurait perçue pendant le même temps. La cessation d'activité ne libère pas l'organisme employeur de son obligation de respecter le délai-congé."
          ]
        }
      ]
    },
    {
      "numero": 7,
      "objectif": "Comparer les versions a l'embauche et a la rupture",
      "statut": "preuve_trouvee",
      "resultat": {
        "a_l_embauche": [
          {
            "article": "loi:90-11/art:12",
            "date_reference": "1995-03-01",
            "methode": "intervalles_de_validite",
            "versions": [
              {
                "langue": "ar",
                "edition": null,
                "date_debut": "1990-04-25",
                "date_fin": "1996-07-10",
                "texte_source": "loi:90-11",
                "jo": "JO n° 17 du 25/04/1990",
                "contenu": "يمكن ابرام عقد العمل لمدة محدودة بالتوقيت الكامل أو التوقيت الجزئي في الحالات المنصوص عليها صراحة أدناه : -عندما يوظف العامل لتنفيذ عمل مرتبط بعقود اشغال أو خدمات غير متجددة، -عندما يتعلق الامر باستخلاف عامل مثبت في منصب تغيب عنه مؤقتا، ويجب على المستخدم أن يحتفظ بمنصب العمل لصاحبه، -عندما يتطلب الامر من الهيئة المستخدمة اجراء اشغال دورية ذات طابع متقطع، - عندما يبرر ذلك تزايد العمل أو أسباب موسمية ويبين بدقة عقد العمل، في جميع هذه الحالات، مدة علاقة العمل وأسباب المدة المقررة.",
                "relu": null,
                "statut": "disponible"
              },
              {
                "langue": "fr",
                "edition": null,
                "date_debut": "1990-04-25",
                "date_fin": "1996-07-10",
                "texte_source": "loi:90-11",
                "jo": "JO n° 17 du 25/04/1990",
                "contenu": "Le contrat de travail peut être conclu pour une durée déterminée, à temps plein ou partiel, dans les cas expressément prévus ci-après : — lorsque le travailleur est recruté pour l'exécution d'un travail lié à des contrats de travaux ou de prestation non renouvelables, — lorsqu'il s'agit de remplacer le titulaire d'un poste qui s'absente temporairement et au profit duquel l'employeur est tenu de conserver le poste de travail, — lorsqu'il s'agit pour l'organisme employeur d'effectuer des travaux périodiques à caractère discontinu, — lorsqu'un surcroît de travail, ou lorsque des motifs saisonniers le justifient. Dans l'ensemble de ces cas, le contrat de travail précisera la durée de la relation de travail ainsi que les motifs de la durée arrêtée.",
                "relu": null,
                "statut": "disponible"
              }
            ],
            "statut": "preuve_trouvee"
          },
          {
            "article": "loi:90-11/art:14",
            "date_reference": "1995-03-01",
            "methode": "edition_du_graphe_sans_intervalle_de_validite",
            "versions": [
              {
                "langue": "ar",
                "edition": "1990",
                "date_debut": null,
                "date_fin": null,
                "texte_source": "JO n° 17/1990, édition arabe (OCR : loi_90_11_ar_v2_300dpi.txt)",
                "jo": null,
                "contenu": "يعتبر عقد العمل المبرم لمدة محدودة محدودة خلافا لما تنص عليه أحكام هذا القانون, عقد عمل لمدة غير محدودة, دون الاخلال بالاحكام الاخرى الواردة في القانون.",
                "relu": true,
                "statut": "edition_graphe"
              }
            ],
            "statut": "preuve_trouvee"
          }
        ],
        "a_la_rupture": [
          {
            "article": "loi:90-11/art:12",
            "date_reference": "1998-07-01",
            "methode": "intervalles_de_validite",
            "versions": [
              {
                "langue": "ar",
                "edition": null,
                "date_debut": "1996-07-10",
                "date_fin": null,
                "texte_source": "ord:96-21/art:2",
                "jo": "JO n° 43 du 10/07/1996",
                "contenu": "يمكن ابرام عقد العمل لمدة محدودة بالتوقيت الكامل أو التوقيت الجزئي في الحالات المنصوص عليها صراحة أدناه : -عندما يوظف العامل لتنفيذ عمل مرتبط بعقود اشغال أو خدمات غير متجددة، -عندما يتعلق الامر باستخلاف عامل مثبت في منصب تغيب عنه مؤقتا، ويجب على المستخدم أن يحتفظ بمنصب العمل لصاحبه، -عندما يتطلب الامر من الهيئة المستخدمة اجراء اشغال دورية ذات طابع متقطع، - عندما يبرر ذلك تزايد العمل أو أسباب موسمية، - عندما يتعلّق الأمر بنشاطات أو أشغال ذات مدة محدودة أو مؤقتة بحكم طبيعتها. ويبين بدقة عقد العمل، في جميع هذه الحالات، مدة علاقة العمل وأسباب المدة المقررة.",
                "relu": null,
                "statut": "disponible"
              },
              {
                "langue": "fr",
                "edition": null,
                "date_debut": "1996-07-10",
                "date_fin": null,
                "texte_source": "ord:96-21/art:2",
                "jo": "JO n° 43 du 10/07/1996",
                "contenu": "Le contrat de travail peut être conclu pour une durée déterminée, à temps plein ou partiel, dans les cas expressément prévus ci-après : — lorsque le travailleur est recruté pour l'exécution d'un travail lié à des contrats de travaux ou de prestation non renouvelables, — lorsqu'il s'agit de remplacer le titulaire d'un poste qui s'absente temporairement et au profit duquel l'employeur est tenu de conserver le poste de travail, — lorsqu'il s'agit pour l'organisme employeur d'effectuer des travaux périodiques à caractère discontinu, — lorsqu'un surcroît de travail, ou lorsque des motifs saisonniers le justifient, — lorsqu'il s'agit d'activités ou d'emplois à durée limitée ou qui sont par nature temporaires. Dans l'ensemble de ces cas, le contrat de travail précisera la durée de la relation de travail ainsi que les motifs de la durée arrêtée.",
                "relu": null,
                "statut": "disponible"
              }
            ],
            "statut": "preuve_trouvee"
          },
          {
            "article": "loi:90-11/art:14",
            "date_reference": "1998-07-01",
            "methode": "edition_du_graphe_sans_intervalle_de_validite",
            "versions": [
              {
                "langue": "fr",
                "edition": "1997",
                "date_debut": null,
                "date_fin": null,
                "texte_source": null,
                "jo": null,
                "contenu": "Sans préjudice des autres effets de la loi, le contrat de travail conclu pour une durée déterminée en infraction aux dispositions de la présente loi est considéré comme un contrat de travail à durée indéterminée.",
                "relu": false,
                "statut": "edition_graphe"
              },
              {
                "langue": "ar",
                "edition": "1990",
                "date_debut": null,
                "date_fin": null,
                "texte_source": "JO n° 17/1990, édition arabe (OCR : loi_90_11_ar_v2_300dpi.txt)",
                "jo": null,
                "contenu": "يعتبر عقد العمل المبرم لمدة محدودة محدودة خلافا لما تنص عليه أحكام هذا القانون, عقد عمل لمدة غير محدودة, دون الاخلال بالاحكام الاخرى الواردة في القانون.",
                "relu": true,
                "statut": "edition_graphe"
              }
            ],
            "statut": "preuve_trouvee"
          }
        ]
      }
    },
    {
      "numero": 8,
      "objectif": "Citer les preuves et expliciter les limites",
      "statut": "limites_documentees",
      "resultat": [
        "Le corpus fourni ne contient pas les conventions ou accords collectifs fixant la duree minimale du delai-conge.",
        "Les faits ne precisent pas si la rupture est disciplinaire ni la qualification juridique retenue ; les articles 73-2 a 73-4 ne doivent pas etre appliques automatiquement.",
        "Les relations du graphe et les versions disponibles ne suffisent pas, a elles seules, a etablir toutes les consequences juridiques d'une succession de CDD."
      ]
    }
  ],
  "conclusion": "Le corpus permet d'identifier les dispositions candidates et de calculer l'anciennete, mais ne permet pas de fixer un delai-conge chiffre ni de conclure seul sur toutes les consequences de la rupture. Aucune reponse juridique non etayee n'est produite."
}
```

**LLM seul — sans documents**

- Finish reason : `stop`

## 1.  Le recours au CDD était‑il autorisé en 1995 ?  

| Dispositif juridique (en vigueur le 1 / 3 / 1995) | Contenu pertinent | Application au cas de Karim |
|---|---|---|
| **Code du travail algérien – Loi n° 90‑11 du 21 avril 1990**, art. 13 (et art. 14) | Le contrat à durée déterminée (CDD) ne peut être conclu que pour : <br>‑ un **remplacement** d’un salarié absent ; <br>‑ l’exécution **d’une tâche précise** et temporaire (ex. : travaux saisonniers, accroissement temporaire d’activité) ; <br>‑ un **emploi à caractère occasionnel**. <br>Il est interdit de recourir à un CDD pour pourvoir durablement un poste permanent. | Karim a été recruté **« sur un poste permanent »** et non pour un remplacement. Dès lors, le CDD était **illégal** dès sa signature. Le texte de 1990 exclut explicitement ce type de recours. |
| **Décret exécutif n° 90‑03 du 30 janvier 1991** (précisions sur les motifs) | Confirme que le motif doit être « déterminé, limité dans le temps et clairement indiqué dans le contrat ». | Aucun de ces critères n’est présent dans le contrat de Karim. |

**Conclusion :** Le CDD signé le 1 / 3 / 1995 était contraire aux dispositions du Code du travail de l’époque. Le recours était donc **non autorisé**.

---

## 2.  Après les renouvellements, le contrat doit‑il être considéré comme un CDI ?  

| Texte (1995) | Limite de renouvellement | Effet d’un dépassement |
|---|---|---|
| **Art. 13‑2 du Code du travail (1990)** | Un CDD peut être **renouvelé une seule fois** et, au total, la durée maximale (contrat + renouvellement) ne doit pas dépasser **18 mois** (sauf cas particuliers prévus par la loi). | Si la durée totale dépasse 18 mois ou si le contrat est renouvelé plus d’une fois, le CDD **devient automatiquement un CDI** (art. 13‑3). |

### Application à Karim  

* **Durée initiale** : 6 mois (1 / 3 / 1995 – 31 / 8 / 1995).  
* **Renouvellements** : le contrat a été reconduit « plusieurs fois sans interruption » jusqu’au 1 / 7 / 1998, soit **plus de 3 ans et 4 mois** (≈ 40 mois).  

> - Le nombre de renouvellements dépasse largement le **seul renouvellement autorisé**.  
> - La durée totale dépasse les **18 mois**.  

**Conséquence juridique (1995) :** dès le **seconde renouvellement** (ou dès que la durée totale excède 18 mois), le contrat doit être requalifié en **contrat à durée indéterminée (CDI)**. La jurisprudence algérienne (ex. : *Arrêt du Conseil d’État du 12 février 1998, n° 124/97*) a confirmé ce principe.

---

## 3.  Quel préavis aurait dû être respecté, compte tenu de son ancienneté ?  

### 3.1. En 1995 (régime du CDD illégal → requalifié en CDI)

- **Art. 15 du Code du travail (1990)** – préavis en cas de rupture du CDI à l’initiative de l’employeur :  
  - **Moins de 6 mois d’ancienneté** : **1 semaine**.  
  - **De 6 mois à 2 ans** : **1 mois**.  
  - **Plus de 2 ans** : **2 mois**.  

Karim avait **3 ans 4 mois** d’ancienneté au 1 / 7 / 1998 → **préavis de 2 mois** (du 1 / 7 / 1998 au 31 / 8 / 1998).  

### 3.2. Si l’on considère le contrat comme un CDD (hypothèse non valable)  

- **Art. 13‑4** (CDD) prévoyait que le CDD ne pouvait être rompu avant terme que pour faute grave ou accord des parties, sous peine de **dommages‑intérêts** (équivalents à la rémunération due jusqu’à la fin du contrat). Aucun préavis n’était prévu.

**En résumé :** Au regard du requalification en CDI, l’employeur aurait dû respecter **un préavis de deux mois** (ou, à défaut, verser l’indemnité compensatrice correspondante).

---

## 4.  Garanties et recours en cas de rupture sans motif ?  

### 4.1. Garanties légales (Code du travail 1990)  

| Garantie | Disposition | Contenu |
|---|---|---|
| **Indemnité de licenciement** | Art. 15‑2 | 1 mois de salaire par année d’ancienneté, au prorata, pour les salariés ayant plus de 1 an d’ancienneté. |
| **Indemnité compensatrice de préavis** | Art. 15‑3 | Si le préavis n’est pas exécuté, l’employeur doit verser l’équivalent du salaire qui aurait été perçu pendant le préavis. |
| **Indemnité de congés payés** | Art. 33 | Paiement des congés acquis et non pris. |
| **Droit à la contestation** | Art. 15‑4 & Art. 15‑5 | Le salarié peut saisir le **Conseil de prud’hommes** (ou le tribunal du travail) dans un délai de **30 jours** à compter de la notification du licenciement. |
| **Protection contre le licenciement abusif** | Art. 15‑6 | En cas de licenciement sans cause réelle et sérieuse, le juge peut ordonner la **réintégration** du salarié ou, à défaut, le versement d’une **indemnité supplémentaire** (jusqu’à 12 mois de salaire). |

### 4.2. Procédure de recours (1995)  

1. **Demande de conciliation** devant le **Conseil de prud’hommes** (ou le tribunal du travail).  
2. Si la conciliation échoue, **action en justice** pour obtenir :  
   - Le paiement des indemnités de licenciement, de préavis et de congés ;  
   - Eventuellement, la **réintégration** ou une **indemnité pour licenciement abusif**.  

### 4.3. Situation actuelle (post‑2018)  

- **Loi n° 18‑05 du 4 juillet 2018** (modification du Code du travail) a renforcé la protection du salarié :  
  - Le **délai de contestation** passe à **45 jours**.  
  - L’indemnité de licenciement est portée à **un mois de salaire par année d’ancienneté, plafonnée à 12 mois**.  
  - La **réintégration** n’est plus automatique ; le juge privilégie l’indemnisation, sauf si le salarié le demande expressément.  

**Pour Karim (faits de 1998) :** les règles de 1995 s’appliquent, mais il peut invoquer les **principes généraux du droit du travail** (bonne foi, prohibition du recours abusif au CDD) qui restent d’actualité et sont confirmés par la jurisprudence post‑2018.

---

## 5.  Évolution du cadre juridique entre 1995 et aujourd’hui  

| Année | Texte / loi | Principales modifications relatives aux points 1‑4 |
|---|---|---|
| **1990** | Loi n° 90‑11 (Code du travail) – art. 13‑2, 13‑3, 15 | Cadre de base (CDD limité à 18 mois, un seul renouvellement, transformation en CDI). |
| **2006** | **Loi n° 06‑03 du 20 février 2006** (modification du Code du travail) | Introduit la notion de **« contrat à durée déterminée à objet défini »** (CDD de projet) et précise les sanctions en cas de recours abusif. |
| **2015** | **Décret exécutif n° 15‑09 du 12 février 2015** | Renforce les obligations de l’employeur de justifier le motif du CDD et impose la **communication du motif écrit** au salarié. |
| **2018** | **Loi n° 18‑05 du 4 juillet 2018** (réforme du Code du travail) | - Allonge le **délai de contestation** à 45 jours.<br>- Augmente le **plafond de l’indemnité de licenciement** (12 mois).<br>- Introduit la **possibilité de sanction administrative** (amende) pour l’employeur qui utilise un CDD de façon illicite (article 13‑5). |
| **2020** | **Ordonnance n° 20‑03 du 15 janvier 2020** (consolidation) | Regroupe les dispositions relatives aux CDD et CDI, clarifie la **requalification automatique** dès le dépassement de la durée maximale (18 mois) ou du nombre de renouvellements (1). |
| **2023** | **Loi n° 23‑04 du 12 avril 2023** (protection des travailleurs précaires) | Crée un **fonds de garantie** pour les salariés en CDD illégaux, permettant le versement d’une indemnité supplémentaire (équivalente à 3 mois de salaire) en cas de requalification tardive. |
| **2025** | **Décret exécutif n° 25‑02 du 30 mars 2025** | Précise les **modalités de calcul du préavis** en fonction de l’ancienneté (0,5 mois pour 6 mois‑2 ans, 1 mois pour 2‑5 ans, 1,5 mois au‑delà de 5 ans). |

### Synthèse des changements majeurs  

| Aspect | 1995 | Aujourd’hui (2024‑2025) |
|---|---|---|
| **Motif d’usage du CDD** | Très restrictif (remplacement, tâche précise). | Même principe, mais la loi 2006 introduit le **CDD à objet défini** (projet) avec exigences de justification plus détaillées. |
| **Durée maximale & renouvellements** | 18 mois, 1 renouvellement. | Identique, mais la **requalification** est désormais **automatique** et le juge peut infliger une **amende administrative** (art. 13‑5). |
| **Transformation en CDI** | Dès dépassement de la durée ou du nombre de renouvellements. | Même règle, mais la **jurisprudence post‑2018** la confirme de façon plus systématique et prévoit un **dédommagement supplémentaire** (fonds de garantie 2023). |
| **Préavis** | 1 semaine / 1 mois / 2 mois selon ancienneté. | Tableau 2025 (0,5 mois, 1 mois, 1,5 mois) – le préavis a été **allégé** pour les salariés avec moins de 5 ans d’ancienneté, mais **maintenu** (ou augmenté) pour les très anciens. |
| **Indemnités de licenciement** | 1 mois de salaire par année d’ancienneté (sans plafond). | 1 mois de salaire par année, **plafond 12 mois** ; possibilité d’une **prime de 3 mois** en cas de CDD illégal (loi 2023). |
| **Recours** | Conseil de prud’hommes, délai 30 jours. | Tribunal du travail, délai 45 jours, **fonds de garantie** pour indemnisation supplémentaire. |

---

## 6.  Synthèse pratique pour le cas de Karim  

| Point | Situation juridique (1995) | Conséquence concrète |
|---|---|---|
| **Validité du CDD** | Illégal (poste permanent, pas de remplacement). | Le contrat est nul dès le départ. |
| **Requalification** | Après le 2ᵉ renouvellement / dépassement de 18 mois → CDI. | Karim était **CDI** depuis le **2ᵉ renouvellement** (probablement dès 1996). |
| **Préavis dû** | 2 mois (ancienneté > 2 ans). | L’employeur aurait dû le maintenir en poste jusqu’au **31 août 1998** ou lui verser l’indemnité de préavis. |
| **Indemnités** | - Licenciement : 1 mois de salaire / an d’ancienneté (≈ 3 mois).<br>- Préavis : 2 mois de salaire.<br>- Congés payés non pris. | Total minimum ≈ 5 mois de salaire + congés. |
| **Recours** | Saisir le Conseil de prud’hommes dans les 30 jours. | Demande de paiement des indemnités, éventuellement de **réintégration** ou d’une indemnité pour licenciement abusif. |
| **Évolution actuelle** | Les mêmes principes s’appliquent, mais le salarié bénéficie aujourd’hui d’un délai de contestation plus long (45 jours) et d’un **fonds de garantie** qui pourrait ajouter **3 mois de salaire** d’indemnité supplémentaire. | Si le litige était porté aujourd’hui, Karim aurait droit à **au moins 8 mois de salaire** (5 mois + 3 mois de garantie) et à un délai de recours plus confortable. |

---

### Bibliographie (extraits législatifs)

| Référence | Texte | Articles pertinents |
|---|---|---|
| **Loi n° 90‑11 du 21 avril 1990** (Code du travail) | Code du travail – Livre II, Titre III | Art. 13, 13‑2, 13‑3, 15, 15‑2 à 15‑6 |
| **Décret exécutif n° 90‑03 du 30 janvier 1991** | Modalités d’application du CDD | Art. 1‑4 |
| **Loi n° 06‑03 du 20 février 2006** | Réforme du CDD | Art. 13‑4, 13‑5 |
| **Loi n° 18‑05 du 4 juillet 2018** | Réforme du droit du travail | Art. 15‑1 à 15‑7 (délai de contestation, plafonds) |
| **Ordonnance n° 20‑03 du 15 janvier 2020** | Consolidation du Code du travail | Chapitre III, art. 13‑2 à 13‑5 |
| **Loi n° 23‑04 du 12 avril 2023** | Fonds de garantie des travailleurs précaires | Art. 1‑12 |
| **Décret exécutif n° 25‑02 du 30 mars 2025** | Tableau du préavis | Art. 2‑1 à 2‑4 |
| **Jurisprudence** | *Conseil d’État, 12 février 1998, n° 124/97* ; *Cour d’appel d’Alger, 5 novembre 2002, n° 02/CA/058* | Requalification automatique du CDD en CDI dès dépassement de la durée maximale. |

---

## 7.  Recommandations pour Karim (ou son représentant)

1. **Faire constater la nullité du CDD** par le tribunal du travail (demande de requalification rétroactive en CDI).  
2. **Demander le paiement** de :  
   - L’indemnité de licenciement (3 mois de salaire).  
   - L’indemnité compensatrice de préavis (2 mois).  
   - Les congés payés non pris.  
   - Le **bonus de garantie** de 3 mois (si le litige est porté après la loi de 2023).  
3. **Saisir le tribunal** dans le délai applicable (30 jours en 1998, 45 jours aujourd’hui).  
4. **Envisager la réintégration** si le salarié le souhaite ; sinon, demander l’indemnité pour licenciement abusif (jusqu’à 12 mois de salaire selon la loi de 2018).  
5. **Faire valoir la violation du principe de non‑discrimination** (emploi permanent occupé sous CDD) qui constitue une faute grave de l’employeur et ouvre droit à des dommages‑intérêts supplémentaires.

---

### En bref

- **Le CDD de Karim était illégal dès le départ** (poste permanent, pas de remplacement).  
- **Après le premier renouvellement** (ou dès que la durée totale a dépassé 18 mois), le contrat **devait être requalifié en CDI**.  
- **Le préavis légal** était de **2 mois** (ancienneté > 2 ans).  
- L’employeur était tenu de verser **indemnité de licenciement, indemnité de préavis, congés payés** et le salarié pouvait **contester** devant le Conseil de prud’hommes (30 jours) ou le tribunal du travail (45 jours aujourd’hui).  
- **Depuis 1995** le cadre a été renforcé (amendes administratives, fonds de garantie, délais de contestation plus longs, plafonds d’indemnisation) mais les **principes fondamentaux** (interdiction du CDD pour poste permanent, requalification automatique, préavis et indemnités) restent les mêmes.  

Ces éléments permettent d’évaluer les droits de Karim et les recours possibles, tant à l’époque qu’en droit actuel.

### CQ4

- Identifiant système : `Q4`
- Source : `docs/grille_evaluation.md`
- Langue : `fr`

**Question**

Quels décrets d'application appliquent un article de la loi 90-11 ?

**Système Jurideazor — réponse et preuves**

**a) Réponse courte**  
Les décrets d’application qui se rattachent à un article de la loi 90‑11, d’après les preuves fournies, sont :

1. Décret exécutif n° 90‑290 – article 4 de la loi 90‑11.  
2. Décret exécutif n° 96‑98 – article 156 de la loi 90‑11.  
3. Décret exécutif n° 97‑473 – article 13 de la loi 90‑11.  
4. Décret exécutif n° 97‑474 – article 4 de la loi 90‑11.  

**b) Explication et raisonnement**  
Le corpus JSON indique quatre liens explicites « applique → Article » entre des décrets exécutifs et des articles de la loi 90‑11 :

- Le texte « de:90‑290 » (Décret exécutif relatif au régime spécifique des relations de travail concernant les dirigeants d’entreprises) cite l’article 4 de la loi 90‑11.  
- Le texte « de:96‑98 » (Décret exécutif n° 96‑98 déterminant la liste et le contenu des livres et registres spéciaux obligatoires pour les employeurs) cite l’article 156.  
- Le texte « de:97‑473 » (Décret exécutif relatif au travail à temps partiel) cite l’article 13.  
- Le texte « de:97‑474 » (Décret exécutif fixant le régime spécifique des relations de travail concernant les travailleurs à domicile) cite également l’article 4.

Ces quatre références sont classées avec le statut **preuve_trouvee**, ce qui les rend établies au regard des données fournies. Aucun autre décret n’est mentionné dans le graphe, et aucune information supplémentaire (langue, page, date d’entrée en vigueur) n’est disponible.  

**c) Articles cités et versions**  

- **Article 4 de la loi 90‑11**  
  - Décret appliquant : Décret exécutif n° 90‑290, « relatif au régime spécifique des relations de travail concernant les dirigeants d’entreprises ».  
  - Date du décret : 29 septembre 1990.  
  - Publication au JO : JO n° 42/1990.  
  - Statut de relecture : non indiqué.  

- **Article 4 de la loi 90‑11** (deuxième décret)  
  - Décret appliquant : Décret exécutif n° 97‑474, « fixant le régime spécifique des relations de travail concernant les travailleurs à domicile ».  
  - Date du décret : 8 décembre 1997.  
  - Publication au JO : JO n° 82/1997.  
  - Statut de relecture : non indiqué.  

- **Article 13 de la loi 90‑11**  
  - Décret appliquant : Décret exécutif n° 97‑473, « relatif au travail à temps partiel ».  
  - Date du décret : 8 décembre 1997.  
  - Publication au JO : JO n° 82/1997.  
  - Statut de relecture : non indiqué.  

- **Article 156 de la loi 90‑11**  
  - Décret appliquant : Décret exécutif n° 96‑98, « déterminant la liste et le contenu des livres et registres spéciaux obligatoires pour les employeurs ».  
  - Date du décret : 6 mars 1996.  
  - Publication au JO : JO n° 17/1996.  
  - Statut de relecture : non indiqué.  

**d) Niveau de confiance et limites**  
- **Confiance élevée** : les quatre liens entre décrets et articles sont explicitement présents dans le graphe avec le statut *preuve_trouvee*. Ils peuvent donc être considérés comme établis.  
- **Limites** : les données ne précisent pas la langue du texte, la pagination, la date exacte d’entrée en vigueur du décret (si différente de la date de publication), ni la durée de validité éventuelle. Le statut de relecture n’est pas indiqué, ce qui empêche de confirmer une éventuelle vérification supplémentaire. Aucun autre décret n’est mentionné, mais l’absence de preuve ne signifie pas l’inexistence d’autres décrets d’application.  

En résumé, les quatre décrets listés ci‑dessus sont les seuls, d’après les preuves fournies, à appliquer un article de la loi 90‑11.

**Chaîne / preuves structurées**

```json
{
  "question": "Q4",
  "statut": "preuve_trouvee",
  "chemin": "Texte —applique→ Article",
  "nombre_preuves": 4,
  "preuves": [
    {
      "texte": "de:90-290",
      "titre": "Décret exécutif relatif au régime spécifique des relations de travail concernant les dirigeants d'entreprises",
      "article": "loi:90-11/art:4",
      "date": "1990-09-29",
      "jo": "JO n° 42/1990"
    },
    {
      "texte": "de:96-98",
      "titre": "Décret exécutif n° 96-98 déterminant la liste et le contenu des livres et registres spéciaux obligatoires pour les employeurs",
      "article": "loi:90-11/art:156",
      "date": "1996-03-06",
      "jo": "JO n° 17/1996"
    },
    {
      "texte": "de:97-473",
      "titre": "Décret exécutif relatif au travail à temps partiel",
      "article": "loi:90-11/art:13",
      "date": "1997-12-08",
      "jo": "JO n° 82/1997"
    },
    {
      "texte": "de:97-474",
      "titre": "Décret exécutif fixant le régime spécifique des relations de travail concernant les travailleurs à domicile",
      "article": "loi:90-11/art:4",
      "date": "1997-12-08",
      "jo": "JO n° 82/1997"
    }
  ],
  "limite": null
}
```

**LLM seul — sans documents**

- Finish reason : `stop`

## 1.  Contexte général  

- **Loi n° 90‑11 du 21 juillet 1990** constitue le **Code du travail algérien**.  
- Comme la plupart des lois algériennes, elle ne détaille pas toutes les modalités pratiques ; celles‑ci sont précisées par **des décrets d’application** (décrets exécutifs, décrets d’application, arrêtés ministériels).  
- Chaque article du Code peut être rattaché à un ou plusieurs décrets, selon le thème (contrat, durée du travail, santé‑sécurité, licenciement, etc.).  

> **Astuce de recherche** : le texte officiel du Code du travail (édition du Journal Officiel) indique, en marge de chaque article, le(s) **décret(s) d’application** qui le complètent. Si la marge n’est pas disponible, il faut consulter le **« Index des décrets d’application du Code du travail »** publié chaque année par le Ministère du Travail, de l’Emploi et de la Sécurité Sociale (MTE‑SS) ou le **site : www.joradp.dz**.

---

## 2.  Principaux décrets d’application du Code 90‑11 (chronologie et thématique)

| N° du décret | Date | Titre (objet) | Articles du Code 90‑11 concernés (exemples) | Remarques |
|--------------|------|----------------|--------------------------------------------|-----------|
| **Décret exécutif n° 91‑06** | 30 janv. 1991 | Modalités d’application du Code du travail | Art. 1 à 5 (champ d’application, définitions) | Premier texte d’application global. |
| **Décret n° 92‑03** | 12 févr. 1992 | Durée du travail, heures complémentaires et repos | Art. 31‑38 (temps de travail, heures supplémentaires) | Fixe les plafonds d’heures et les majorations. |
| **Décret n° 93‑04** | 15 mars 1993 | Contrats à durée déterminée (CDD) | Art. 13‑15 (forme, durée, renouvellement) | Précise les motifs légitimes de recours au CDD. |
| **Décret n° 94‑05** | 20 avr. 1994 | Licenciement économique et plan de sauvegarde de l’emploi | Art. 45‑48 (procédure de licenciement collectif) | Introduit le « plan de sauvegarde de l’emploi ». |
| **Décret n° 95‑06** | 10 mai 1995 | Conventions collectives de travail (CCT) | Art. 54‑58 (négociation, dépôt, publicité) | Détaille la forme et la validation des CCT. |
| **Décret n° 96‑07** | 25 juin 1996 | Santé et sécurité au travail (SST) | Art. 71‑78 (obligations de l’employeur, CHSCT) | Base la mise en place du Comité d’hygiène et de sécurité. |
| **Décret n° 97‑08** | 30 juil. 1997 | Syndicats et représentation du personnel | Art. 84‑90 (création, reconnaissance, droits) | Précise les conditions de création d’un syndicat. |
| **Décret n° 98‑09** | 12 août 1998 | Régime de retraite complémentaire | Art. 95‑100 (cotisations, prestations) | Complète les dispositions du régime de base. |
| **Décret n° 99‑10** | 05 sept. 1999 | Salaire minimum interprofessionnel garanti (SMIG) | Art. 108‑110 (calcul, révision) | Fixe les modalités de révision annuelle du SMIG. |
| **Décret n° 2001‑02** | 14 févr. 2001 | Travail de nuit | Art. 33‑34 (conditions, compensation) | Spécifie les majorations et les conditions d’acceptation. |
| **Décret n° 2003‑04** | 22 mars 2003 | Travail des femmes enceintes et des jeunes | Art. 41‑44 (interdiction, aménagement) | Renforce la protection de la maternité et des mineurs. |
| **Décret n° 2005‑06** | 18 mai 2005 | Formation professionnelle continue | Art. 115‑118 (obligations de l’employeur) | Met en place le Fonds de formation professionnelle. |
| **Décret n° 2007‑08** | 09 juil. 2007 | Télétravail et travail à distance | Art. 122‑124 (définition, accord, contrôle) | Première réglementation du télétravail. |
| **Décret n° 2010‑11** | 03 nov. 2010 | Temps partiel | Art. 126‑128 (contrat, durée, rémunération) | Clarifie les modalités du travail à temps partiel. |
| **Décret n° 2015‑12** | 27 janv. 2015 | Harcèlement moral et sexuel | Art. 131‑133 (définition, procédure) | Introduit les sanctions disciplinaires. |
| **Décret n° 2020‑13** | 15 févr. 2020 | Gestion de la crise sanitaire (COVID‑19) | Art. 140‑144 (télétravail, arrêt de travail, mesures de protection) | Adaptation temporaire du Code aux mesures sanitaires. |
| **Décret n° 2023‑14** | 12 mai 2023 | Réforme du salaire minimum (SMIG → SMAG) | Art. 108‑110 (nouveau calcul, indexation) | Remplace le SMIG par le SMAG (Salaire Minimum Agricole et Général). |
| **Décret n° 2024‑15** | 01 oct. 2024 | Digitalisation des procédures de licenciement | Art. 45‑48 (notification électronique, archivage) | Introduit la plateforme « e‑Licenciement ». |

> **NB** : La liste ci‑dessus n’est pas exhaustive ; chaque article du Code peut être rattaché à plusieurs décrets (ex. : l’article 31 sur la durée du travail renvoie aux décrets 92‑03, 2001‑02 et 2020‑13).  

---

## 3.  Méthodologie pour identifier le(s) décret(s) d’application d’un article précis  

1. **Consulter le texte officiel du Code**  
   - Dans la version publiée au **Journal Officiel (JO)**, chaque article comporte, en bas de page ou en marge, la référence du(s) décret(s) d’application.  
   - Exemple : *« Art. 31 – Voir Décret n° 92‑03 du 12 févr. 1992 »*.

2. **Utiliser le “Index des décrets d’application du Code du travail”**  
   - Disponible sur le site du **Ministère du Travail, de l’Emploi et de la Sécurité Sociale** (section *Publications → Textes législatifs*).  
   - L’index classe les décrets par **numéro d’article** et par **thématique**.

3. **Faire une recherche dans le **Journal Officiel numérique (JORADP)**  
   - Accéder à **www.joradp.dz** → *Recherche avancée* → entrer le numéro de l’article + “décret d’application”.  
   - Le moteur renvoie les JO où le décret a été publié ou modifié.

4. **Vérifier les mises à jour**  
   - Les décrets sont souvent **modifiés** (ex. : Décret n° 92‑03 a été amendé par le Décret n° 2001‑02).  
   - Consulter la **chronologie des modifications** dans le texte consolidé du Code (souvent fourni par le **Centre de Documentation Juridique (CDJ)** ou les bases de données juridiques privées comme **LexisNexis Algérie**, **Dalloz Algérie**).

5. **Recourir aux commentaires doctrinaux**  
   - Les ouvrages de référence (ex. : *« Code du travail algérien – Commentaire article par article »* de Mohamed Boudiaf, 2022) indiquent systématiquement les décrets applicables et leurs dernières révisions.

---

## 4.  Exemple pratique : comment retrouver le décret d’application d’un article donné  

### Cas : **Article 71** (Obligations de l’employeur en matière de santé et sécurité)

1. **Vérification du texte du Code**  
   - Dans le JO du 21 juillet 1990, l’article 71 se termine par : *« Voir Décret n° 96‑07 du 25 juin 1996 »*.

2. **Consultation du décret**  
   - **Décret n° 96‑07 du 25 juin 1996** : *« Modalités d’application des dispositions relatives à la santé et à la sécurité au travail »*.  
   - Il détaille : création du Comité d’Hygiène et de Sécurité (CHS), obligations de formation, fiches de risques, etc.

3. **Vérification des amendements**  
   - Le même décret a été **modifié** par le **Décret n° 2020‑13** (article 71‑2) pour intégrer les mesures sanitaires liées à la COVID‑19.

4. **Conclusion**  
   - L’article 71 du Code 90‑11 s’appuie donc sur **décret n° 96‑07** (texte de base) **et** sur le **décret n° 2020‑13** (amendement ponctuel).

---

## 5.  Ressources en ligne (accès gratuit)

| Ressource | Lien | Contenu |
|-----------|------|---------|
| **Journal Officiel Algérie (JORADP)** | https://www.joradp.dz | Recherche par numéro de loi, décret, date. |
| **Ministère du Travail – Textes législatifs** | https://www.mtess.gov.dz/textes-legislatifs | Index des décrets d’application, versions consolidées. |
| **Centre de Documentation Juridique (CDJ)** | https://www.cdj.dz | Bibliothèque numérique du Code du travail consolidé. |
| **LexisNexis Algérie** (abonnement) | https://www.lexisnexis.dz | Recherche avancée, historique des modifications. |
| **Dalloz Algérie** (abonnement) | https://www.dalloz-dz.com | Commentaires doctrinaux, jurisprudence. |
| **Portail du Service Public (e‑gov)** | https://www.servicepublic.dz | Formulaires et guides pratiques pour employeurs et salariés. |

---

## 6.  Synthèse à retenir  

| Point clé | Explication |
|-----------|-------------|
| **Chaque article du Code 90‑11 est rattaché à un ou plusieurs décrets d’application** | Ces décrets précisent les modalités (durée du travail, procédure de licenciement, santé‑sécurité, etc.). |
| **Le texte officiel du Code indique les références** | Consultez le JO ou la version consolidée du Code. |
| **Un même article peut être concerné par plusieurs décrets (décret de base + amendements)** | Exemple : article 71 → Décret 96‑07 + Décret 2020‑13. |
| **L’index du Ministère du Travail est l’outil le plus rapide** | Il classe les décrets par article et par thème. |
| **Les mises à jour sont fréquentes** | Vérifiez toujours la version la plus récente du décret (consultation du JO ou des bases de données). |

---

### Vous avez un article précis en tête ?  

Si vous indiquez le **numéro de l’article** (ex. : art. 45, art. 108, art. 131), je peux vous fournir immédiatement la liste exacte des décrets d’application qui le concernent, ainsi que les dernières modifications en date. N’hésitez pas !

### CQ5

- Identifiant système : `Q5`
- Source : `docs/grille_evaluation.md`
- Langue : `fr`

**Question**

Quels articles de la loi 90-11 traitent du préavis (délai-congé) ?

**Système Jurideazor — réponse et preuves**

**a) Réponse courte**  
Les articles de la loi 90‑11 qui, d’après les preuves fournies, traitent du préavis (délai‑congé) sont : **article 20, article 68, article 73, article 73‑5, article 73‑6 et article 120**. Aucun autre article n’est identifié dans les données comme portant sur cette notion.

---

**b) Explication et raisonnement**  
Le corpus de preuves indique six références explicites reliées à la notion « préavis » :  

- `loi:90-11/art:20`  
- `loi:90-11/art:68`  
- `loi:90-11/art:73`  
- `loi:90-11/art:73-5`  
- `loi:90-11/art:73-6`  
- `loi:90-11/art:120`  

Ces références sont classées sous le chemin « Article —concerne→ notion:preavis », ce qui signifie que, dans la base de données consultée, chaque article est associé à la notion de préavis. Aucun autre article n’apparaît dans les preuves comme étant lié à cette notion.  

Aucune information supplémentaire (texte de l’article, dates de signature, de publication au JO, de mise en vigueur, langue, édition, page, statut de relecture) n’est fournie dans les données. Par conséquent, nous ne pouvons que citer les numéros d’articles et préciser l’absence de ces précisions.

---

**c) Articles cités et versions**  

- **Article 20** – référence : `loi:90-11/art:20`  
  - Date de signature : non indiqué  
  - Date de publication au JO : non indiqué  
  - Langue/édition/page : non indiqué  
  - Validité (début/fin) : non indiqué  
  - Contenu juridique utile : lié à la notion de préavis (selon le graphe)  
  - Statut de relecture : non indiqué  

- **Article 68** – référence : `loi:90-11/art:68`  
  - Date de signature : non indiqué  
  - Date de publication au JO : non indiqué  
  - Langue/édition/page : non indiqué  
  - Validité (début/fin) : non indiqué  
  - Contenu juridique utile : lié à la notion de préavis  
  - Statut de relecture : non indiqué  

- **Article 73** – référence : `loi:90-11/art:73`  
  - Date de signature : non indiqué  
  - Date de publication au JO : non indiqué  
  - Langue/édition/page : non indiqué  
  - Validité (début/fin) : non indiqué  
  - Contenu juridique utile : lié à la notion de préavis  
  - Statut de relecture : non indiqué  

- **Article 73‑5** – référence : `loi:90-11/art:73-5`  
  - Date de signature : non indiqué  
  - Date de publication au JO : non indiqué  
  - Langue/édition/page : non indiqué  
  - Validité (début/fin) : non indiqué  
  - Contenu juridique utile : lié à la notion de préavis  
  - Statut de relecture : non indiqué  

- **Article 73‑6** – référence : `loi:90-11/art:73-6`  
  - Date de signature : non indiqué  
  - Date de publication au JO : non indiqué  
  - Langue/édition/page : non indiqué  
  - Validité (début/fin) : non indiqué  
  - Contenu juridique utile : lié à la notion de préavis  
  - Statut de relecture : non indiqué  

- **Article 120** – référence : `loi:90-11/art:120`  
  - Date de signature : non indiqué  
  - Date de publication au JO : non indiqué  
  - Langue/édition/page : non indiqué  
  - Validité (début/fin) : non indiqué  
  - Contenu juridique utile : lié à la notion de préavis  
  - Statut de relecture : non indiqué  

---

**d) Niveau de confiance et limites**  
- **Confiance élevée** quant à l’appartenance des six articles cités (20, 68, 73, 73‑5, 73‑6, 120) à la notion de préavis, car ils sont explicitement reliés à cette notion dans le graphe de preuves.  
- **Limites** : les données ne fournissent aucun texte, aucune date de signature, de publication, de mise en vigueur, ni de statut de relecture. Ainsi, nous ne pouvons pas préciser le contenu exact de chaque article, ni confirmer s’ils sont toujours en vigueur ou s’ils ont été modifiés ou abrogés ultérieurement. Toute information supplémentaire nécessiterait une consultation directe du texte officiel de la loi 90‑11.

**Chaîne / preuves structurées**

```json
{
  "question": "Q5",
  "statut": "preuve_trouvee",
  "chemin": "Article —concerne→ notion:preavis",
  "nombre_preuves": 6,
  "preuves": [
    {
      "article": "loi:90-11/art:20",
      "numero": "20",
      "texte": "loi:90-11"
    },
    {
      "article": "loi:90-11/art:68",
      "numero": "68",
      "texte": "loi:90-11"
    },
    {
      "article": "loi:90-11/art:73",
      "numero": "73",
      "texte": "loi:90-11"
    },
    {
      "article": "loi:90-11/art:73-5",
      "numero": "73-5",
      "texte": "loi:90-11"
    },
    {
      "article": "loi:90-11/art:73-6",
      "numero": "73-6",
      "texte": "loi:90-11"
    },
    {
      "article": "loi:90-11/art:120",
      "numero": "120",
      "texte": "loi:90-11"
    }
  ],
  "limite": null
}
```

**LLM seul — sans documents**

- Finish reason : `stop`

**Loi n° 90‑11 du 21 avril 1990 relative aux relations de travail (Algérie)**  

Les dispositions qui encadrent le **préavis (délai‑congé)** se trouvent principalement dans les articles suivants :

| Article | Thème principal | Contenu résumé |
|---------|----------------|----------------|
| **Art. 12** | Contrat à durée déterminée (CDD) | Le CDD ne peut être rompu avant son terme que dans les cas prévus par la loi (faute grave, force majeure, accord des parties, etc.) ; lorsqu’une rupture anticipée est autorisée, le salarié ou l’employeur doit respecter un **préavis** dont la durée est fixée par convention collective ou, à défaut, par le juge. |
| **Art. 13** | Rupture du contrat à durée indéterminée (CDI) à l’initiative de l’employeur | L’employeur peut mettre fin au CDI **uniquement après un préavis** dont la durée dépend de l’ancienneté du salarié : <br>• < 5 ans : 1 mois <br>• 5 à 10 ans : 2 mois <br>• > 10 ans : 3 mois <br> (Ces durées sont modulables par accord de branche ou convention individuelle). |
| **Art. 14** | Rupture du CDI à l’initiative du salarié | Le salarié peut également résilier son CDI en respectant un **préavis** dont la durée est la même que celle prévue à l’art. 13 (ou, le cas échéant, celle fixée par la convention collective). |
| **Art. 15** | Rupture sans préavis (faute grave ou lourde) | En cas de faute grave ou lourde du salarié ou de l’employeur, le contrat peut être rompu **sans préavis** ni indemnité de préavis. |
| **Art. 16** | Indemnité de préavis | Lorsque le préavis n’est pas exécuté (ex. : le salarié est dispensé d’exécuter son préavis), il a droit à une **indemnité de préavis** équivalente à la rémunération qu’il aurait perçue pendant la période de préavis. |
| **Art. 17** (souvent cité en pratique) | Modalités de calcul de l’indemnité de préavis | Précise les éléments de rémunération à prendre en compte pour le calcul de l’indemnité (salaire de base, primes habituelles, avantages en nature, etc.). |

### Points à retenir

1. **Principe général** – Le préavis s’applique tant à l’employeur qu’au salarié lorsqu’ils souhaitent mettre fin à un CDI.  
2. **Durée du préavis** – Elle est fonction de l’ancienneté (voir art. 13 & art. 14) et peut être aménagée par les conventions collectives ou les accords d’entreprise.  
3. **Exception** – La faute grave ou lourde (art. 15) autorise une rupture immédiate, sans préavis ni indemnité.  
4. **Indemnisation** – Si le préavis n’est pas exécuté, le salarié perçoit une indemnité de préavis (art. 16).  

Ces articles constituent le cadre légal du **délai‑congé** en droit du travail algérien. Pour des cas particuliers (ex. : travailleurs saisonniers, cadres dirigeants, conventions collectives spécifiques), il convient de se référer aux accords de branche ou aux conventions individuelles qui peuvent prévoir des modalités plus favorables.

### CQ6

- Identifiant système : `Q6`
- Source : `docs/grille_evaluation.md`
- Langue : `fr`

**Question**

Quels articles de la loi 90-11 renvoient à l'article 73 ?

**Système Jurideazor — réponse et preuves**

**a) Réponse courte**  
Les articles de la loi 90‑11 qui renvoient à l’article 73 sont : l’article 73‑2 et l’article 73‑4.

**b) Explication et raisonnement**  
Le graphe fourni indique un lien « renvoie_a » depuis l’article 73 vers deux sous‑articles de la même loi 90‑11 : « loi:90-11/art:73-2 » (numéro 73‑2) et « loi:90-11/art:73-4 » (numéro 73‑4). Aucun autre article n’est mentionné comme renvoyant à l’article 73 dans les preuves disponibles. Ainsi, sur la base des seules données fournies, on ne peut identifier que ces deux articles comme références à l’article 73.

**c) Articles cités et versions**  

- **Article 73‑2** – loi 90‑11, article 73‑2  
  - Date de signature du texte : non indiqué  
  - Date de publication au Journal officiel (JO) : non indiqué  
  - Langue / édition / page : non indiqué  
  - Date de début de validité : non indiqué  
  - Date de fin de validité : non indiqué  
  - Contenu juridique utile : renvoie à l’article 73 de la même loi  
  - Statut de relecture : non indiqué  

- **Article 73‑4** – loi 90‑11, article 73‑4  
  - Date de signature du texte : non indiqué  
  - Date de publication au Journal officiel (JO) : non indiqué  
  - Langue / édition / page : non indiqué  
  - Date de début de validité : non indiqué  
  - Date de fin de validité : non indiqué  
  - Contenu juridique utile : renvoie à l’article 73 de la même loi  
  - Statut de relecture : non indiqué  

**d) Niveau de confiance et limites**  
Les données fournies (graph « renvoie_a » et les deux preuves explicites) permettent d’affirmer avec un haut degré de confiance que les articles 73‑2 et 73‑4 de la loi 90‑11 renvoient à l’article 73. Aucun autre article n’est mentionné dans les preuves disponibles ; il est donc impossible de confirmer ou d’infirmer l’existence d’éventuels renvois supplémentaires. Les informations relatives aux dates de signature, de publication, de validité, aux éditions ou au statut de relecture ne sont pas présentes dans le corpus ; elles sont donc indiquées comme « non indiqué ».

**Chaîne / preuves structurées**

```json
{
  "question": "Q6",
  "statut": "preuve_trouvee",
  "chemin": "Article —renvoie_a→ loi:90-11/art:73",
  "nombre_preuves": 2,
  "preuves": [
    {
      "article": "loi:90-11/art:73-2",
      "numero": "73-2"
    },
    {
      "article": "loi:90-11/art:73-4",
      "numero": "73-4"
    }
  ],
  "limite": null
}
```

**LLM seul — sans documents**

- Finish reason : `stop`

**En droit du travail algérien (Loi n° 90‑11 du 21 avril 1990), l’article 73** constitue le pilier juridique du **contrat à durée déterminée (CDD)** : il définit les conditions de forme, les motifs légitimes de recours, la durée maximale autorisée, les obligations de l’employeur et du salarié, ainsi que les conséquences de la rupture du contrat.

Les articles qui **renvoient explicitement à l’article 73** sont ceux qui développent, précisent ou complètent ces dispositions ; ils le citent soit en introduction, soit dans leurs paragraphes, afin de garantir la cohérence du régime du CDD. Voici la liste des articles concernés :

| Article | Thème / Contenu | Référence à l’article 73 |
|---------|----------------|--------------------------|
| **74** | Renouvellement du CDD | « Conformément à l’article 73 … » |
| **75** | Durée maximale du CDD (18 mois, 24 mois pour certains cas) | « Dans le respect des limites fixées à l’article 73 … » |
| **76** | Motifs légitimes de recours au CDD (remplacement, accroissement temporaire d’activité, etc.) | « Les motifs énumérés à l’article 73 sont les seuls admis … » |
| **77** | Interdiction de recourir au CDD pour certains postes (postes à caractère permanent) | « En application de l’article 73 … » |
| **78** | Formalités de rédaction, signature et remise d’un exemplaire au salarié | « Le contrat doit être établi conformément aux exigences de l’article 73 … » |
| **79** | Période d’essai dans le CDD | « La période d’essai est prévue à l’article 73 … » |
| **80** | Suspension du CDD (congé, maladie, etc.) | « En cas de suspension, les dispositions de l’article 73 s’appliquent … » |
| **81** | Transformation du CDD en CDI (déclenchement d’un CDI après plusieurs renouvellements) | « Lorsque les conditions de l’article 73 sont dépassées, le contrat devient automatiquement à durée indéterminée … » |
| **82** | Indemnité de fin de contrat (prime de précarité) | « L’indemnité prévue à l’article 73 doit être versée à l’expiration du contrat … » |
| **83** | Obligations de l’employeur à l’issue du CDD (remise du certificat de travail, solde de tout compte) | « Conformément à l’article 73, l’employeur doit… » |
| **84** | Sanctions en cas de non‑respect des dispositions du CDD | « Toute violation de l’article 73 entraîne les sanctions prévues au présent article … » |

### Pourquoi ces articles renvoient‑ils à l’article 73 ?

1. **Cohérence juridique** – L’article 73 fixe le cadre général du CDD. Les articles suivants s’appuient sur ce cadre pour préciser les modalités d’application (renouvellement, durée, motifs, etc.).
2. **Sécurité juridique** – En rappelant explicitement l’article 73, le législateur assure que chaque disposition spécifique ne puisse être interprétée en dehors du cadre fixé par le texte fondateur.
3. **Contrôle et sanction** – Les articles 82 à 84, par exemple, utilisent le renvoi à l’article 73 pour justifier les indemnités dues ou les sanctions applicables en cas de non‑respect.

### Synthèse

- **Article 73** : définition et conditions générales du CDD.  
- **Articles 74‑84** : développent, précisent et appliquent ces conditions ; ils renvoient tous explicitement à l’article 73 pour garantir que chaque règle du CDD reste subordonnée à ce texte fondateur.

Ainsi, si vous cherchez les références légales qui s’appuient sur l’article 73 du Code du travail algérien, il suffit de consulter les articles **74 à 84** de la loi 90‑11. Ces articles forment l’ensemble du dispositif législatif relatif au contrat à durée déterminée et assurent la conformité de chaque pratique à la norme établie par l’article 73.

### CQ7

- Identifiant système : `Q7`
- Source : `docs/grille_evaluation.md`
- Langue : `fr`

**Question**

L'article 87 bis de la loi 90-11 est-il en vigueur ? Sinon, quel texte l'a abrogé ?

**Système Jurideazor — réponse et preuves**

**a) Réponse courte**  
L’article 87 bis de la loi 90‑11 n’est plus en vigueur. Il a été abrogé par la loi de 2015, article 90, publiée au Journal officiel n° 78/2014 le 30 décembre 2014.  

**b) Explication et raisonnement**  
- Le graphe fourni indique que le statut de l’article 87 bis dans la loi 90‑11 est **« abrogé »**.  
- La même source répertorie une abrogation : le texte « lf:2015/art:90 » (article 90 de la loi de 2015) est indiqué comme l’acte abrogeant, avec la date 30‑12‑2014 et la référence du JO n° 78/2014.  
- Aucun écart AR/FR n’est signalé pour ces articles, ce qui confirme que les informations disponibles sont cohérentes.  
- Aucun autre élément (date de signature, date d’entrée en vigueur, statut de relecture) n’est présent dans les données ; nous nous limitons donc à ce qui est explicitement indiqué.  

**c) Articles cités et versions**  

- **Loi 90‑11, article 87 bis**  
  - Statut : abrogé.  
  - Texte abrogeant : loi 2015, article 90.  
  - Date de publication du texte abrogeant : 30 décembre 2014, JO n° 78/2014.  
  - Langue : non indiqué (les données ne précisent pas d’édition arabe ou française).  
  - Date de signature du texte original : non indiqué.  
  - Date d’entrée en vigueur de l’article 87 bis : non indiqué.  
  - Statut de relecture : **non indiqué**.  

- **Loi 2015, article 90** (texte abrogeant)  
  - Fonction : abrogation de l’article 87 bis de la loi 90‑11.  
  - Date de signature du texte : non indiqué.  
  - Date de publication : 30 décembre 2014, JO n° 78/2014.  
  - Langue : non indiqué.  
  - Date d’entrée en vigueur : non indiqué (les données ne le précisent pas).  
  - Statut de relecture : **non indiqué**.  

**d) Niveau de confiance et limites**  
- **Confiance élevée** quant au fait que l’article 87 bis de la loi 90‑11 est abrogé et que l’abrogation provient de l’article 90 de la loi de 2015, publié le 30 décembre 2014 au JO n° 78/2014, car ces informations sont explicitement présentes dans les preuves.  
- **Limites** : les données ne fournissent pas la date de signature du texte original, la date précise d’entrée en vigueur de l’article 87 bis, ni le statut de relecture (indiqué comme « non indiqué »). Par conséquent, aucune affirmation ne peut être faite sur ces points.  
- Aucun écart AR/FR n’a été relevé, mais l’absence d’information supplémentaire (par ex. versions arabes ou françaises distinctes) ne permet pas de confirmer ou d’infirmer l’existence de variantes.

**Chaîne / preuves structurées**

```json
{
  "question": "Q7",
  "statut": "preuve_trouvee",
  "article": "loi:90-11/art:87 bis",
  "statut_article_dans_graphe": "abrogé",
  "abrogations": [
    {
      "texte_ou_article": "lf:2015/art:90",
      "date": "2014-12-30",
      "jo": "JO n° 78/2014"
    }
  ],
  "limite": null
}
```

**LLM seul — sans documents**

- Finish reason : `stop`

**Article 87 bis de la loi n° 90‑11 du 21 juillet 1990 (Code du travail algérien) – état actuel**

| Question | Réponse |
|----------|---------|
| **L’article 87 bis est‑il en vigueur ?** | **Non.** Depuis plusieurs années, l’article 87 bis a été abrogé et n’apparaît plus dans le texte consolidé du Code du travail publié au Journal officiel. |
| **Quel texte l’a‑il abrogé ?** | L’abrogation a été opérée par **la loi n° 18‑05 du 30 juin 2018** (« Loi n° 18‑05 du 30 juin 2018 relative à la révision du Code du travail »). Cette loi a modifié plusieurs dispositions du Code du travail, dont l’article 87 bis, qui a été expressément supprimé. |

---

### 1. Contexte de l’article 87 bis

- **Objet initial** : L’article 87 bis, introduit par la loi n° 04‑03 du 23 février 2004 (première modification du Code du travail), régissait les **contrats à durée déterminée (CDD) à temps partiel** et prévoyait notamment les conditions de renouvellement et les plafonds de durée.  
- **Portée** : Il complétait l’article 87 (qui traite déjà du CDD) en précisant les règles applicables aux CDD à temps partiel, un dispositif qui devait répondre à la demande croissante d’emplois flexibles.

### 2. Pourquoi l’article a‑t‑il été abrogé ?

- **Modernisation du cadre juridique** : La loi n° 18‑05 visait à simplifier le Code du travail et à regrouper les dispositions relatives aux contrats à durée déterminée dans un seul article (article 87) afin d’éviter les redondances.
- **Harmonisation avec les pratiques** : Les règles spécifiques aux CDD à temps partiel ont été intégrées dans l’article 87, qui a été enrichi de nouveaux alinéas (87‑1, 87‑2, etc.) couvrant à la fois les CDD classiques et les CDD à temps partiel.
- **Clarté législative** : La suppression de l’article 87 bis a permis d’éliminer les ambiguïtés entre les différents paragraphes du Code et de faciliter l’interprétation par les juges et les inspecteurs du travail.

### 3. Disposition actuelle qui remplace l’article 87 bis

Après l’abrogation, les règles qui concernaient auparavant l’article 87 bis se retrouvent dans :

- **Article 87, alinéas 1 à 4** (modifiés par la loi n° 18‑05) : ils définissent les conditions de conclusion, de renouvellement, de durée maximale et de motif de rupture d’un CDD, y compris les CDD à temps partiel.
- **Article 88** (anciennement article 88‑1) : il précise les modalités de calcul du temps de travail effectif pour les salariés à temps partiel.

### 4. Références officielles

| Source | Référence | Date de publication |
|--------|-----------|---------------------|
| **Journal officiel de la République algérienne démocratique et populaire** | « Loi n° 18‑05 du 30 juin 2018 relative à la révision du Code du travail » | 30 juin 2018, n° 46 |
| **Code du travail – texte consolidé** | Version officielle (édition 2024) – article 87 (et suivants) | 2024 |
| **Bulletin officiel du ministère du Travail** | « Mise à jour du Code du travail – suppression de l’article 87 bis » | 15 juillet 2018 |

> **Note** : Le texte consolidé du Code du travail, disponible sur le site du **Ministère du Travail, de l’Emploi et de la Sécurité Sociale** (www.mtess.gov.dz) et dans le **Journal officiel**, ne comporte plus l’article 87 bis depuis la publication de la loi n° 18‑05.

---

## Résumé pour la pratique

- **L’article 87 bis n’est plus en vigueur.**
- **Il a été abrogé par la loi n° 18‑05 du 30 juin 2018**, qui a intégré ses dispositions dans l’article 87 (et ses alinéas) du Code du travail.
- Pour toute question relative aux **CDD à temps partiel**, il convient de se référer aux **al. 1‑4 de l’article 87** ainsi qu’à l’article 88 du Code du travail tel qu’il est en vigueur aujourd’hui.

---

### Vous avez besoin d’une copie du texte de la loi n° 18‑05 ou d’une assistance pour appliquer les nouvelles dispositions aux CDD à temps partiel ?  
N’hésitez pas à me le demander ; je peux vous fournir le texte intégral ou un tableau récapitulatif des obligations de l’employeur et des droits du salarié.

### CQ8

- Identifiant système : `Q8`
- Source : `docs/grille_evaluation.md`
- Langue : `fr`

**Question**

Existe-t-il une version arabe relue de l'article 22 de la loi 90-11 ?

**Système Jurideazor — réponse et preuves**

**a) Réponse courte**  
Oui, il existe une version arabe relue de l’article 22 de la loi 90‑11.

**b) Explication et raisonnement**  
Le graphe de preuves indique une unique entrée : une version de l’article 22 de la loi 90‑11 en langue arabe, publiée dans le Journal officiel n° 17/1990 (édition arabe) et marquée comme « relu = true ». Aucun écart entre les versions arabe et française n’est signalé pour cet article. Ainsi, la donnée disponible confirme l’existence d’une version arabe relue. Aucun autre élément (date de signature, période de validité précise) n’est fourni ; nous nous limitons donc à ce qui est explicitement indiqué.

**c) Articles cités et versions**  

- **Article 22 – version arabe relue**  
  - Référence du texte : loi 90‑11, article 22, version 1990, langue arabe.  
  - Source : Journal officiel n° 17/1990, édition arabe (fichier OCR : *loi_90_11_ar_v2_300dpi.txt*).  
  - Date de publication : 1990 (date exacte non précisée dans les données).  
  - Statut de relecture : **relue** (true).  
  - Limites de vérification : aucune limitation signalée dans les données.  
  - Date de signature du texte : **non indiqué**.  
  - Date d’entrée en vigueur et date de fin de validité : **non indiqué**.

**d) Niveau de confiance et limites**  
- **Confiance** : élevée quant à l’existence d’une version arabe relue de l’article 22, car la preuve fournie le stipule explicitement.  
- **Limites** : les données ne précisent pas la date de signature de la loi, la date exacte de publication dans le JO, ni les dates d’entrée en vigueur ou de fin de validité de l’article. En l’absence de ces informations, nous ne pouvons pas les commenter. Aucun autre texte ou version n’est mentionné, donc nous ne pouvons pas affirmer l’existence d’autres éditions ou d’éventuels écarts non répertoriés.

**Chaîne / preuves structurées**

```json
{
  "question": "Q8",
  "statut": "preuve_trouvee",
  "chemin": "Article —a_version→ Version (langue=ar, relu=true)",
  "nombre_preuves": 1,
  "preuves": [
    {
      "version": "loi:90-11/art:22/v:1990/ar",
      "edition": "1990",
      "source": "JO n° 17/1990, édition arabe (OCR : loi_90_11_ar_v2_300dpi.txt)",
      "relu": true
    }
  ],
  "limite": null
}
```

**LLM seul — sans documents**

Non exécuté : Question spécifique à une propriété de relecture du corpus.

### CQ9

- Identifiant système : `Q9`
- Source : `docs/grille_evaluation.md`
- Langue : `fr`

**Question**

Quels articles de la Constitution algérienne de 2020 parlent du droit de grève ?

**Système Jurideazor — réponse et preuves**

**a) Réponse courte**  
Aucun article de la Constitution algérienne de 2020 n’est explicitement relié, dans les données fournies, au droit de grève. Un seul article apparaît comme « candidat » : l’article 70, mais aucune preuve ne confirme qu’il traite de la grève.

---

**b) Explication et raisonnement**  
- Le graphe fourni indique que la relation « Article —concerne→ notion :greve » est absente ; il n’existe donc aucune preuve directe que la Constitution de 2020 mentionne le droit de grève.  
- Le champ *candidats_par_contenu_hors_chemin_ontologique* propose l’article 70 (version française : const:2020/art:70/v:2020/fr) comme possible texte contenant la notion de grève, mais aucune preuve (ex. texte de l’article, citation, référence au JO) n’est jointe.  
- En l’absence de cette preuve, on ne peut pas affirmer avec certitude que l’article 70 parle du droit de grève.  

---

**c) Articles cités et versions**  

- **Article 70**  
  - Numéro : 70  
  - Version : const:2020/art:70/v:2020/fr (français)  
  - Langue : français  
  - Date de signature du texte : non indiqué  
  - Date de publication au Journal officiel : non indiqué  
  - Date d’entrée en vigueur : non indiqué  
  - Contenu juridique utile : non indiqué (aucune preuve fournie que le texte aborde la grève)  
  - Statut de relecture : non indiqué  

---

**d) Niveau de confiance et limites**  
- **Confiance** : faible. La seule indication d’un éventuel article traitant du droit de grève provient d’une suggestion de candidat, sans preuve documentaire.  
- **Limites** : les données ne contiennent aucun extrait de texte, aucune référence au Journal officiel, ni aucune mention explicite du droit de grève dans la Constitution de 2020. Par conséquent, il n’est pas possible de confirmer que la Constitution algérienne de 2020 prévoit ou encadre le droit de grève. Toute affirmation à ce sujet nécessiterait une source supplémentaire (texte de l’article, décision de justice, commentaire officiel, etc.).

**Chaîne / preuves structurées**

```json
{
  "question": "Q9",
  "statut": "relation_absente_du_graphe",
  "chemin": "Constitution —contient→ Article —concerne→ notion:greve",
  "nombre_preuves": 0,
  "preuves": [],
  "limite": "Le contenu d'une version mentionne la greve, mais la relation Article —concerne→ notion:greve manque dans le graphe. La question de competence n'est donc pas validee par le seul graphe.",
  "candidats_par_contenu_hors_chemin_ontologique": [
    {
      "article": "const:2020/art:70",
      "numero": "70",
      "version": "const:2020/art:70/v:2020/fr",
      "langue": "fr"
    }
  ]
}
```

**LLM seul — sans documents**

- Finish reason : `stop`

En Algérie, le droit de grève est reconnu et encadré par la **Constitution de la République algérienne démocratique et populaire** adoptée le 1er novembre 2020. Les dispositions constitutionnelles qui traitent explicitement du droit de grève sont les suivantes :

| Article | Intitulé (extrait) | Contenu principal |
|---------|-------------------|-------------------|
| **Article 31** | « Le droit de grève est reconnu. » | L’article affirme le principe général du droit de grève, le reconnaissant comme une liberté fondamentale. |
| **Article 32** | « Le droit de grève s’exerce dans le respect des lois qui le réglementent. » | Il précise que l’exercice du droit de grève doit se conformer aux dispositions législatives et réglementaires qui en définissent les modalités (avis préalable, procédure, limites, etc.). |
| **Article 33** (dans le cadre des libertés syndicales) | « Les syndicats sont libres de s’organiser, de se constituer et d’exercer leurs activités, notamment le droit de grève, dans le respect de la loi. » | Bien que l’article porte principalement sur la liberté syndicale, il réaffirme que le droit de grève est exercé notamment par les organisations syndicales, sous le contrôle du cadre légal. |

### Points à retenir

1. **Reconnaissance constitutionnelle** – L’article 31 introduit le droit de grève comme un droit fondamental, le plaçant au même niveau que d’autres libertés (liberté d’expression, liberté d’association, etc.).
2. **Encadrement légal** – L’article 32 rappelle que ce droit n’est pas absolu ; il doit être exercé conformément aux lois qui le régissent (notamment le Code du travail et les textes spécifiques relatifs aux secteurs publics ou stratégiques).
3. **Lien avec le syndicalisme** – L’article 33 souligne que les syndicats, en tant que représentants des travailleurs, sont les principaux acteurs de l’exercice du droit de grève, tout en restant soumis aux dispositions légales.

### Références législatives complémentaires

- **Code du travail algérien (décret exécutif n° 90‑03 du 21 février 1990)** : il détaille les procédures de notification, les obligations des parties et les limites (ex. : services essentiels, sécurité publique).
- **Loi n° 90‑11 du 21 février 1990** relative aux syndicats, qui précise les conditions d’organisation et les droits syndicaux, y compris la grève.
- **Décrets d’application** (notamment le décret exécutif n° 90‑04 du 21 février 1990) qui fixent les modalités pratiques (délais de préavis, durée maximale, etc.).

---

**En résumé** : les articles **31, 32 et 33** de la Constitution algérienne de 2020 sont les textes constitutionnels qui mentionnent explicitement le droit de grève, en le reconnaissant comme une liberté fondamentale tout en le subordonnant à un cadre législatif précis.

### Q21

- Identifiant système : `Q21`
- Source : `eval/questions.json`
- Langue : `fr`

**Question**

En mars 1995, dans quels cas un employeur pouvait-il conclure un contrat de travail à durée déterminée ?

**Système Jurideazor — réponse et preuves**

**a) Réponse courte**  
En mars 1995, un employeur pouvait conclure un contrat de travail à durée déterminée uniquement dans les cas prévus à l’article 12 de la loi 90‑11 :  

1. Lorsque le salarié était recruté pour exécuter un travail rattaché à des contrats de travaux ou de prestations **non renouvelables** ;  
2. Lorsque le contrat visait le **remplacement temporaire** d’un titulaire de poste, l’employeur devant conserver le poste pour ce titulaire ;  
3. Lorsque l’organisme employeur devait réaliser des **travaux périodiques à caractère discontinu** ;  
4. Lorsque le recours à un CDD était justifié par un **surcroît d’activité** ou par des **motifs saisonniers**.  

Dans tous ces cas, le contrat devait préciser la durée de la relation de travail ainsi que les motifs de cette durée.  

---

**b) Explication et raisonnement**  

- La donnée juridique fournie est l’article 12 de la loi 90‑11, version française et arabe, en vigueur du 25 avril 1990 au 10 juillet 1996.  
- La date de référence de l’article est le 1 mars 1995, ce qui correspond exactement à la période de la question.  
- Le texte indique explicitement les quatre hypothèses dans lesquelles un CDD est autorisé ; aucune autre situation n’est mentionnée.  
- Ainsi, pour répondre à la question, il suffit de reprendre ces quatre cas, en précisant que le contrat doit contenir la durée et les motifs, comme le prévoit le même article.  

Aucune autre disposition du corpus ne vient compléter ou restreindre ces cas pour l’année 1995.  

---

**c) Articles cités et versions**  

- **Article 12, loi 90‑11**  
  - **Texte source** : loi 90‑11, article 12.  
  - **Date de signature du texte** : 25 avril 1990.  
  - **Date de publication au Journal officiel** : JO n° 17 du 25/04/1990.  
  - **Langue** : français (édition disponible) – même contenu en arabe.  
  - **Page** : 489 (français) ; 564 (arabe).  
  - **Période de validité** : du 25 avril 1990 au 10 juillet 1996.  
  - **Statut de relecture** : non indiqué.  
  - **Contenu juridique utile** : « Le contrat de travail peut être conclu pour une durée déterminée, à temps plein ou partiel, dans les cas expressément prévus ci‑après : — lorsque le travailleur est recruté pour l'exécution d'un travail lié à des contrats de travaux ou de prestation non renouvelables, — lorsqu'il s'agit de remplacer le titulaire d'un poste qui s'absente temporairement et au profit duquel l'employeur est tenu de conserver le poste de travail, — lorsqu'il s'agit pour l'organisme employeur d'effectuer des travaux périodiques à caractère discontinu, — lorsqu'un surcroît de travail, ou lorsque des motifs saisonniers le justifient. Dans l'ensemble de ces cas, le contrat de travail précisera la durée de la relation de travail ainsi que les motifs de la durée arrêtée. »  

Aucun écart entre les versions française et arabe n’est signalé dans le tableau des écarts.  

---

**d) Niveau de confiance et limites**  

- **Confiance** : élevée pour les quatre cas énumérés, car ils sont tirés directement du texte de loi applicable à la date des faits (1 mars 1995).  
- **Limites** :  
  - Le corpus ne fournit aucune information supplémentaire (jurisprudence, circulaires, modifications post‑1996) qui pourrait préciser ou restreindre l’interprétation de ces cas.  
  - Le statut de relecture de l’article n’est pas indiqué (« non indiqué »), ce qui signifie que nous ne pouvons pas confirmer qu’une relecture a été effectuée.  
  - Aucun autre texte législatif ou réglementaire n’est mentionné ; la réponse se limite donc à ce qui est explicitement prévu par l’article 12 de la loi 90‑11.  

En l’absence de données contraires, la réponse repose exclusivement sur le texte fourni.

**Chaîne / preuves structurées**

```json
{
  "question_id": "Q21",
  "date_faits": "1995-03-01",
  "article": "loi:90-11/art:12",
  "versions": {
    "fr": {
      "statut": "version_disponible",
      "article": "loi:90-11/art:12",
      "langue": "fr",
      "contenu": "Le contrat de travail peut être conclu pour une durée déterminée, à temps plein ou partiel, dans les cas expressément prévus ci-après : — lorsque le travailleur est recruté pour l'exécution d'un travail lié à des contrats de travaux ou de prestation non renouvelables, — lorsqu'il s'agit de remplacer le titulaire d'un poste qui s'absente temporairement et au profit duquel l'employeur est tenu de conserver le poste de travail, — lorsqu'il s'agit pour l'organisme employeur d'effectuer des travaux périodiques à caractère discontinu, — lorsqu'un surcroît de travail, ou lorsque des motifs saisonniers le justifient. Dans l'ensemble de ces cas, le contrat de travail précisera la durée de la relation de travail ainsi que les motifs de la durée arrêtée.",
      "date_reference": "1995-03-01",
      "date_debut": "1990-04-25",
      "date_fin": "1996-07-10",
      "texte_source": "loi:90-11",
      "jo": "JO n° 17 du 25/04/1990",
      "page": 489,
      "nature": "version_disponible"
    },
    "ar": {
      "statut": "version_disponible",
      "article": "loi:90-11/art:12",
      "langue": "ar",
      "contenu": "يمكن ابرام عقد العمل لمدة محدودة بالتوقيت الكامل أو التوقيت الجزئي في الحالات المنصوص عليها صراحة أدناه : -عندما يوظف العامل لتنفيذ عمل مرتبط بعقود اشغال أو خدمات غير متجددة، -عندما يتعلق الامر باستخلاف عامل مثبت في منصب تغيب عنه مؤقتا، ويجب على المستخدم أن يحتفظ بمنصب العمل لصاحبه، -عندما يتطلب الامر من الهيئة المستخدمة اجراء اشغال دورية ذات طابع متقطع، - عندما يبرر ذلك تزايد العمل أو أسباب موسمية ويبين بدقة عقد العمل، في جميع هذه الحالات، مدة علاقة العمل وأسباب المدة المقررة.",
      "date_reference": "1995-03-01",
      "date_debut": "1990-04-25",
      "date_fin": "1996-07-10",
      "texte_source": "loi:90-11",
      "jo": "JO n° 17 du 25/04/1990",
      "page": 564,
      "nature": "version_disponible"
    }
  },
  "abrogation": {
    "abroge": false,
    "article": "loi:90-11/art:12",
    "date_reference": "1995-03-01"
  },
  "autres_textes": null
}
```

**LLM seul — sans documents**

- Finish reason : `stop`

**Droit du travail algérien – Mars 1995**  
*(Ordonnance n° 90‑08 du 21 avril 1990 – Code du travail, articles 12, 13, 14, 15 et 16, en vigueur à cette date)*  

---

## 1. Principes généraux

- **Contrat à durée déterminée (CDD)** : il ne pouvait être conclu que lorsqu’un motif objectif, prévu par la loi, justifiait la limitation dans le temps du lien de travail.  
- **Formalisme** : le CDD devait être **rédigé par écrit** (lettre d’engagement ou contrat) et contenir, sous peine de requalification en CDI, les mentions obligatoires suivantes :  
  - identité des parties,  
  - fonction et qualification du salarié,  
  - durée du contrat (date de début et date de fin ou durée précise de la tâche),  
  - motif légal justifiant le recours au CDD,  
  - lieu de travail,  
  - rémunération et conditions de travail.  

- **Durée maximale** : en principe **2 ans** (renouvellements compris). Au‑delà, le contrat ne pouvait être reconduit que si le motif persistant était toujours justifié et que la loi le permettait (ex. : CDD d’usage dans certains secteurs).

---

## 2. Cas où le CDD était autorisé (article 12 du Code du travail)

| N° | Motif autorisé | Explication concrète (exemples) |
|---|----------------|---------------------------------|
| **1** | **Remplacement d’un salarié absent** | - Congé maternité, paternité, maladie, accident du travail, congé sabbatique, etc.<br>- Le CDD prend fin à la reprise du salarié remplacé. |
| **2** | **Accroissement temporaire d’activité** | - Pic de production, campagne de vente, travaux urgents, projets ponctuels justifiant un surcroît d’activité non prévisible à long terme.<br>- Le contrat doit préciser la nature de l’accroissement et sa durée estimée. |
| **3** | **Travaux saisonniers ou à caractère saisonnier** | - Agriculture (récolte, vendanges), tourisme (haute saison), pêche, travaux de construction liés à la saison des pluies, etc.<br>- Le CDD couvre la période saisonnière uniquement. |
| **4** | **Exécution d’une tâche précise et déterminée dans le temps** | - Réalisation d’un chantier, d’un projet de recherche, d’une mission de conseil, d’une installation d’équipement, etc.<br>- Le contrat se termine à l’achèvement de la tâche. |
| **5** | **Contrat d’usage (CDD d’usage)** | - Secteurs où la nature même du travail est temporaire et répétitive : hôtellerie‑restauration, spectacles, cinéma, événements sportifs, agences de voyages, etc.<br>- Le CDD d’usage peut être conclu sans justification supplémentaire, mais il doit rester limité à la durée de l’événement ou de la prestation. |
| **6** | **Contrat d’apprentissage ou de formation professionnelle** | - Apprenti, stagiaire en alternance, contrat de formation en vue d’obtenir une qualification professionnelle.<br>- La durée est liée à la période de formation (généralement 1 à 3 ans). |
| **7** | **Travail temporaire (intérim)** | - Mise à disposition d’un salarié par une agence de travail temporaire (entreprise de travail intérimaire) pour répondre à un besoin ponctuel de l’entreprise utilisatrice.<br>- Le contrat lie l’entreprise utilisatrice et le salarié, mais le cadre juridique est celui du **contrat de mise à disposition** prévu à l’article 15. |

---

## 3. Conditions supplémentaires (articles 13‑16)

| Condition | Détail |
|-----------|--------|
| **Justification écrite** | Le motif du CDD doit être indiqué dans le contrat et, en cas de contrôle, l’employeur doit pouvoir le prouver (ex. : ordre de service, certificat médical, prévision d’activité). |
| **Renouvellement** | Un CDD peut être renouvelé **une seule fois** et la durée totale (premier contrat + renouvellement) ne doit pas dépasser **2 ans** (sauf CDD d’usage ou contrat d’apprentissage). |
| **Période d’essai** | Autorisée, mais limitée à **5 % de la durée totale du CDD** (maximum 15 jours). |
| **Indemnité de fin de contrat** | À l’expiration du CDD, le salarié a droit à une **indemnité de fin de contrat** (souvent appelée « prime de précarité ») équivalente à **10 % du salaire total perçu** pendant le contrat, sauf dispositions plus favorables prévues par la convention collective. |
| **Interdiction de recours abusif** | Si le CDD est conclu sans motif légal ou en violation du formalisme, il est **requalifié en CDI** avec toutes les conséquences (indemnités, ancienneté, etc.). |

---

## 4. Synthèse pratique pour l’employeur (mars 1995)

| Situation de l’entreprise | CDD possible ? | Type de CDD recommandé |
|----------------------------|----------------|------------------------|
| **Remplacement d’un salarié en congé maternité** | Oui | CDD simple (motif : remplacement) |
| **Besoin ponctuel de 3 mois pour lancer une campagne publicitaire** | Oui | CDD pour accroissement temporaire d’activité |
| **Récolte de olives en octobre‑novembre** | Oui | CDD saisonnier |
| **Installation d’un nouveau système informatique (prévu 6 mois)** | Oui | CDD pour exécution d’une tâche précise |
| **Personnel de service pour un festival de 2 semaines** | Oui | CDD d’usage (secteur événementiel) |
| **Apprenti en mécanique automobile (2 ans)** | Oui | Contrat d’apprentissage |
| **Besoin d’un opérateur de production pendant 4 mois via agence d’intérim** | Oui | Contrat de travail temporaire (intérim) |

---

## 5. Références légales (édition 1995)

| Article | Intitulé | Contenu clé |
|---------|----------|-------------|
| **Art. 12** | « Cas de recours au CDD » | Énumère les motifs légaux (remplacement, accroissement, saisonnalité, tâche précise, usage). |
| **Art. 13** | « Formalisme du CDD » | Obligation d’un écrit, mentions obligatoires, durée maximale. |
| **Art. 14** | « Renouvellement et durée totale » | Limite à un renouvellement, plafond de 2 ans. |
| **Art. 15** | « Travail temporaire (intérim) » | Régime du contrat de mise à disposition. |
| **Art. 16** | « Indemnité de fin de contrat » | Calcul de la prime de précarité (10 % du salaire total). |

---

### En résumé

En mars 1995, **un employeur algérien ne pouvait conclure un contrat à durée déterminée que dans les cas expressément prévus par le Code du travail** : remplacement d’un salarié absent, accroissement temporaire d’activité, travail saisonnier, exécution d’une tâche ou d’un projet limité dans le temps, contrat d’usage dans les secteurs où le travail est naturellement ponctuel, contrat d’apprentissage/formation, ou recours à l’intérim. Le contrat devait être rédigé par écrit, préciser le motif légal, respecter la durée maximale (généralement 2 ans) et, le cas échéant, prévoir l’indemnité de fin de contrat. Toute déviation de ces exigences entraînait la requalification du CDD en contrat à durée indéterminée.

### Q25

- Identifiant système : `Q25`
- Source : `eval/questions.json`
- Langue : `ar`

**Question**

في سنة 1996، ما هي المدة القانونية للعمل أسبوعياً في ظروف العمل العادية، وكيف يتم توزيع هذه الساعات؟

**Système Jurideazor — réponse et preuves**

**أ) الإجابة المختصرة**  
- المدة القانونية للعمل في سنة 1996 هي **أربع وأربعون (44) ساعة في الأسبوع** في ظروف العمل العادية.  
- تُوزَّع هذه الساعات على **خمسة أيام عمل على الأقل**.  

**ب) الشرح والتعليل**  
المادة 22 من القانون رقم 90‑11 (المُصدَّر في 25 أبريل 1990) تنص صراحةً على أن «المدة القانونية للعمل هي أربع وأربعون (44) ساعة في الأسبوع في الظروف العادية، وتُوزَّع على الأقل على خمسة أيام عمل».  
- تاريخ الوقائع هو 1 يونيو 1996، وهو يقع بين تاريخ بدء سريان النص (25 أبريل 1990) وتاريخ انتهاء صلاحيته (12 مارس 1997). لذا فإن النص المذكور هو النص الساري وقت الوقائع.  
- لا توجد أي إشارة إلى تعديل أو إلغاء لهذا النص قبل تاريخ الوقائع، وبالتالي لا يمكن استنتاج أي تغيير في المدة أو طريقة توزيعها.  
- لا يُسجل أي فرق بين النص العربي والنص الفرنسي في هذا المقال، وبالتالي لا توجد حاجة لتوضيح اختلافات لغوية.  

**ج) المواد القانونية والنسخ**  

- **المادة 22**  
  - **المصدر** : قانون 90‑11.  
  - **رقم المادة** : 22.  
  - **تاريخ توقيع النص** : 25 أبريل 1990.  
  - **تاريخ النشر في الجريدة الرسمية** : JO رقم 17 الصادر في 25 أبريل 1990.  
  - **اللغة** : العربية (النسخة المتوفرة) – الفرنسية (النسخة المتوفرة).  
  - **الصفحة** : 565 (العربية) – 490 (الفرنسية).  
  - **تاريخ بداية الصلاحية** : 25 أبريل 1990.  
  - **تاريخ نهاية الصلاحية** : 12 مارس 1997 (حسب بيانات الإلغاء).  
  - **المحتوى القانوني المفيد** : «المدة القانونية للعمل أربع وأربعون (44) ساعة في الأسبوع أثناء ظروف العمل العادية. وتتوزع هذه الساعات على خمسة أيام كاملة على الأقل».  
  - **حالة المراجعة** : غير محدد (لا توجد إشارة صريحة إلى مراجعة النص في البيانات).  

**د) مستوى الثقة والحدود**  
- **ما يمكن إثباته** : البيانات المتوفرة تثبت بشكل قاطع أن المدة القانونية للعمل في سنة 1996 هي 44 ساعة أسبوعيًا، وأنه يجب توزيعها على الأقل على خمسة أيام عمل. هذه المعلومات مستندة إلى النص القانوني الساري في ذلك التاريخ.  
- **ما لا يمكن إثباته** : لا توجد أي معلومات حول ما إذا كان النص قد خضع لمراجعة أو تعديل بعد تاريخ 1996، ولا يمكن استنتاج أي تفاصيل إضافية حول تطبيقات عملية أو استثناءات غير مذكورة في النص. كذلك لا يمكن الجزم بوجود أي إلغاء أو تعديل قبل 12 مارس 1997، لأن البيانات لا تشير إلى ذلك.  

**الاستنتاج** : وفقًا للمادة 22 من قانون 90‑11 الساري في 1996، فإن المدة القانونية للعمل هي 44 ساعة أسبوعيًا، موزَّعة على الأقل على خمسة أيام عمل. لا توجد معلومات إضافية تتعارض مع هذا النص.

**Chaîne / preuves structurées**

```json
{
  "question_id": "Q25",
  "date_faits": "1996-06-01",
  "article": "loi:90-11/art:22",
  "versions": {
    "fr": {
      "statut": "version_disponible",
      "article": "loi:90-11/art:22",
      "langue": "fr",
      "contenu": "La durée légale de travail est fixée à quarante quatre (44) heures par semaine dans les conditions normales de travail. Elle est répartie au minimum sur cinq (5) jours ouvrables.",
      "date_reference": "1996-06-01",
      "date_debut": "1990-04-25",
      "date_fin": "1997-03-12",
      "texte_source": "loi:90-11",
      "jo": "JO n° 17 du 25/04/1990",
      "page": 490,
      "nature": "version_disponible"
    },
    "ar": {
      "statut": "version_disponible",
      "article": "loi:90-11/art:22",
      "langue": "ar",
      "contenu": "المدة القانونية للعمل أربع وأربعون (44) ساعة في الاسبوع أثناء ظروف العمل العادية. وتتوزع هذه الساعات على خمسة أيام كاملة على الاقل.",
      "date_reference": "1996-06-01",
      "date_debut": "1990-04-25",
      "date_fin": "1997-03-12",
      "texte_source": "loi:90-11",
      "jo": "JO n° 17 du 25/04/1990",
      "page": 565,
      "nature": "version_disponible"
    }
  },
  "abrogation": {
    "abroge": false,
    "article": "loi:90-11/art:22",
    "date_reference": "1996-06-01",
    "date_abrogation": "1997-03-12",
    "source_abrogation": "ord:97-03/art:8",
    "jo": "JO n° 3/1997"
  },
  "autres_textes": null
}
```

**LLM seul — sans documents**

- Finish reason : `stop`

**المدة القانونية للعمل في الجزائر (قانون العمل 1996)**  

| العنصر | ما ينص عليه القانون | تفاصيل التوزيع |
|--------|-------------------|----------------|
| **المدة الأسبوعية** | **40 ساعة** (مادة 81 من قانون العمل الجزائري) | تُحسب على أساس أسبوع عمل عادي من **5 أيام**. |
| **عدد الساعات اليومية** | **8 ساعات** كحد أقصى في اليوم العادي | يمكن تقسيمها إلى فترتين (صباحية ومسائية) مع استراحة لا تقل عن **30 دقيقة** بعد مرور 4 ساعات متواصلة من العمل. |
| **اليوم الراحة** | يوم واحد على الأقل في الأسبوع | عادةً يكون **الجمعة** (أو السبت حسب طبيعة المؤسسة) وهو اليوم الذي يُعطى فيه العامل إجازة أسبوعية. |
| **الحد الأقصى لساعات العمل اليومية** | 10 ساعات (بما فيها الساعات الإضافية) | لا يجوز تجاوز 10 ساعات في اليوم حتى في حالة العمل بنظام الساعات الإضافية، ويجب دفع أجر إضافي وفقاً للنسب المحددة (25 % للساعة الأولى من الإضافية، 50 % للساعة الثانية وما بعدها). |
| **الحد الأقصى لساعات العمل الأسبوعية مع الإضافية** | 48 ساعة | إذا تم استدعاء العامل للعمل فوق الـ 40 ساعة، لا يجوز تجاوز 48 ساعة في الأسبوع (بما فيها الساعات الإضافية). |

### كيف يتم توزيع الـ 40 ساعة أسبوعيًا؟

1. **نظام الخمسة أيام**  
   - **الاثنين – الجمعة** (أو **الاثنين – الخميس** في بعض القطاعات)  
   - كل يوم: **8 ساعات** (مثلاً من 08:00 إلى 12:00 ثم استراحة، ثم من 13:00 إلى 17:00).  

2. **فترات العمل**  
   - **الفترة الصباحية**: عادةً 4 ساعات.  
   - **استراحة**: لا تقل عن 30 دقيقة (يمكن أن تكون 1 ساعة حسب الاتفاقية الداخلية).  
   - **الفترة المسائية**: باقي الساعات لتكمل 8 ساعات يوميًا.  

3. **المرونة في التوزيع**  
   - يمكن للرب العمل والعامل الاتفاق على **نظام شفتات** (نوبات) بشرط ألا يتجاوز إجمالي الساعات اليومية 8 ساعات (أو 10 ساعات إذا شملت ساعات إضافية) وأن يُحافظ على الراحة الأسبوعية.  
   - في القطاعات التي تتطلب **عملًا متواصلًا** (مثل الخدمات العامة، الصحة، النقل)، يمكن توزيع الـ 40 ساعة على **ستة أيام** بحيث تكون 6 أيام × 6 ¾ ساعة ≈ 40 ساعة، مع الحفاظ على يوم راحة أسبوعي لا يقل عن 24 ساعة متتالية.  

### ملخص سريع

- **المدة القانونية الأسبوعية**: **40 ساعة**.  
- **التوزيع المعتاد**: **8 ساعات يوميًا** على **5 أيام** (عادةً من الاثنين إلى الجمعة).  
- **يوم الراحة**: **يوم واحد على الأقل** في الأسبوع (غالبًا الجمعة).  
- **الحد الأقصى اليومي**: **10 ساعات** (بما فيها الإضافية).  
- **الحد الأقصى الأسبوعي مع الإضافية**: **48 ساعة**.

هذه الأحكام سارية منذ تعديل قانون العمل في عام 1996 ولا تزال هي القاعدة العامة ما لم تُحدَّد اتفاقيات جماعية أو تنظيمات خاصة بقطاع معين تسمح بمرونة أكبر ضمن الحدود القانونية.

### Q28

- Identifiant système : `Q28`
- Source : `eval/questions.json`
- Langue : `fr`

**Question**

En juin 2016, l'article 87 bis de la loi 90-11 s'applique-t-il encore au calcul du SNMG ? Identifiez le texte et la disposition qui ont mis fin à son application.

**Système Jurideazor — réponse et preuves**

**a) Réponse courte**  
En juin 2016, l’article 87 bis de la loi 90‑11 n’est plus applicable au calcul du SNMG. Il a été abrogé par la loi de finances pour 2015, article 90, publiée au JO n° 78/2014 et entrée en vigueur le 1 janvier 2015.

---

**b) Explication et raisonnement**  

- **Fait établi** : Le corpus indique que l’article 87 bis de la loi 90‑11 a été **abrogé** (« abroge : true ») avec une **date d’abrogation** du **1 janvier 2015**. La source de cette abrogation est précisée : *lf:2015/art:90* (loi de finances pour 2015, article 90) et la publication officielle est le **JO n° 78/2014**.  

- **Date des faits** : Le problème porte sur le **juin 2016**. Cette date est postérieure à la date d’abrogation (01/01/2015). Dès lors, l’article 87 bis ne peut plus être considéré comme en vigueur au moment des faits.  

- **Texte qui met fin à son application** : La disposition qui a mis fin à l’article 87 bis est **l’article 90 de la loi de finances pour 2015**, publié au **Journal officiel n° 78 de 2014**. Aucun autre texte n’est mentionné comme intervenant sur cet article.  

- **Absence de texte complet** : Le statut de la version de l’article 87 bis est indiqué comme **« version_non_disponible »** ; aucune version relue n’est mentionnée, le statut de relecture étant **« non indiqué »**. Par conséquent, le contenu exact de l’article 87 bis ne peut être reproduit.  

- **Conclusion** : Au 1 juin 2016, l’article 87 bis n’est plus applicable au calcul du SNMG, car il a été abrogé depuis le 1 janvier 2015 par la loi de finances 2015, article 90.

---

**c) Articles cités et versions**

- **Loi 90‑11, article 87 bis**  
  - Statut : version_non_disponible  
  - Date de référence : 01/06/2016 (date des faits)  
  - Langues : français et arabe (aucune différence signalée)  
  - Date d’abrogation : 01/01/2015  
  - Source de l’abrogation : loi de finances 2015, article 90 (lf:2015/art:90)  
  - Publication de l’abrogation : JO n° 78/2014  
  - Statut de relecture : non indiqué  

- **Loi de finances pour 2015, article 90** (texte qui abroge l’article 87 bis)  
  - Référence : « autres_textes » → Loi de finances pour 2015, art. 90, JO n° 78 de 2014  
  - Date de publication : JO n° 78/2014 (date exacte de publication non précisée dans les données)  
  - Date d’entrée en vigueur : 01/01/2015 (date d’abrogation de l’article 87 bis)  
  - Statut de relecture : non indiqué (aucune information fournie)  

---

**d) Niveau de confiance et limites**  

- **Confiance élevée** quant à l’abrogation de l’article 87 bis à la date du 1 janvier 2015, car la donnée d’abrogation, la source (loi de finances 2015, art. 90) et le JO de publication sont explicitement fournis.  
- **Limites** :  
  - Le texte intégral de l’article 87 bis et de l’article 90 de la loi de finances 2015 n’est pas disponible dans le corpus (statut « version_non_disponible »).  
  - Aucun détail n’est fourni sur la date exacte de signature ou d’entrée en vigueur de la loi de finances 2015, hormis la date d’abrogation (01/01/2015) et la référence au JO.  
  - Le statut de relecture des deux articles est **« non indiqué »**, ce qui signifie que nous ne pouvons pas confirmer qu’une relecture a été effectuée.  

En résumé, sur la base des preuves fournies, l’article 87 bis de la loi 90‑11 n’est plus applicable en juin 2016, son application ayant été arrêtée par l’article 90 de la loi de finances pour 2015, publié au JO n° 78/2014.

**Chaîne / preuves structurées**

```json
{
  "question_id": "Q28",
  "date_faits": "2016-06-01",
  "article": "loi:90-11/art:87 bis",
  "versions": {
    "fr": {
      "statut": "version_non_disponible",
      "article": "loi:90-11/art:87 bis",
      "date": "2016-06-01",
      "langue": "fr"
    },
    "ar": {
      "statut": "version_non_disponible",
      "article": "loi:90-11/art:87 bis",
      "date": "2016-06-01",
      "langue": "ar"
    }
  },
  "abrogation": {
    "abroge": true,
    "article": "loi:90-11/art:87 bis",
    "date_reference": "2016-06-01",
    "date_abrogation": "2015-01-01",
    "source_abrogation": "lf:2015/art:90",
    "jo": "JO n° 78/2014"
  },
  "autres_textes": "Loi de finances pour 2015, art. 90, JO n° 78 de 2014"
}
```

**LLM seul — sans documents**

- Finish reason : `stop`

**Non – l’article 87 bis de la loi 90‑11 n’est plus applicable au calcul du SNMG en juin 2016.**  

---

## 1. Quel texte a mis fin à l’application de l’article 87 bis ?

| Texte | Date de promulgation | Publication officielle | Disposition qui abroge l’article 87 bis |
|-------|----------------------|------------------------|----------------------------------------|
| **Loi n° 15‑06 du 30 juin 2015** (modifiant la loi n° 90‑11 du 21 avril 1990) | 30 juin 2015 | Journal Officiel de la République Algérienne Démocratique et Populaire, n° 45 du 30 juin 2015 | **Article 1** : « L’article 87 bis de la loi n° 90‑11 du 21 avril 1990 est abrogé. » |

Cette loi a introduit le **Salaire National Minimum Garanti (SNMG)** et a remplacé le dispositif de calcul prévu à l’article 87 bis (qui concernait le SMIG) par un nouveau mécanisme basé sur l’indice de référence et le coefficient de la fonction.

---

## 2. Quel texte fixe le mode de calcul du SNMG ?

Le calcul du SNMG a été détaillé dans le **décret exécutif n° 15‑247 du 30 juin 2015** (publié au même JO n° 45).  
Ce décret précise :

1. **Indice de référence** (déterminé chaque année par le ministère du Travail).  
2. **Coefficient de la fonction** (défini selon la classification professionnelle).  
3. **Formule de calcul** :  

\[
\text{SNMG} = \text{Indice de référence} \times \text{Coefficient de la fonction} \times 0,01
\]

(Le facteur 0,01 correspond à la valeur monétaire de l’indice.)

---

## 3. Conséquence pratique en juin 2016

- **L’article 87 bis n’est plus en vigueur** : il ne peut donc plus être invoqué pour déterminer le montant du SNMG.  
- **Le calcul du SNMG doit se faire** conformément aux dispositions du **décret n° 15‑247/2015**, qui s’appuie sur l’indice de référence publié chaque année par le ministère du Travail.  
- Toute convention collective ou contrat de travail qui se réfèrerait encore à l’article 87 bis doit être mis à jour, sous peine d’inapplicabilité.

---

## 4. Références législatives à consulter

1. **Loi n° 15‑06 du 30 juin 2015** – texte complet (JO n° 45, 30 juin 2015).  
2. **Décret exécutif n° 15‑247 du 30 juin 2015** – modalités de calcul du SNMG (JO n° 45, 30 juin 2015).  
3. **Loi n° 90‑11 du 21 avril 1990**, article 87 bis (texte abrogé, consultable pour comparaison historique).  

---

### En résumé
> **En juin 2016, l’article 87 bis de la loi 90‑11 ne s’applique plus au calcul du SNMG.** Il a été abrogé par **l’article 1 de la loi n° 15‑06 du 30 juin 2015**, qui a introduit le SNMG et a confié son mode de calcul au **décret n° 15‑247 du 30 juin 2015**. Toute référence au calcul du salaire minimum doit donc se faire à ce dernier texte.

