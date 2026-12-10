# Évaluation du raisonnement — Jurideazor

- Modèle LLM seul : `openai/gpt-oss-120b`
- Version du prompt : `eval-raisonnement-v2`
- Date : 2026-12-10T10:43:35
- Questions système : 10
- Appels LLM attendus : 9
- Mode système uniquement : False
- LLM seul : aucun document fourni
- Point d'entrée système : `src.reasoning.chaines.chaine_karim / question_competence ; src.reasoning.regles.version_en_vigueur / est_abroge`

| Question | Système | LLM seul | Finish reason | Cache système | Cache LLM |
|---|---|---|---|---|---|
| KARIM | ok | ok | stop | True | True |
| CQ4 | ok | ok | stop | True | True |
| CQ5 | ok | ok | stop | True | True |
| CQ6 | ok | ok | stop | True | True |
| CQ7 | ok | ok | stop | True | True |
| CQ8 | ok | non_applicable | — | True | False |
| CQ9 | ok | ok | stop | True | True |
| Q21 | ok | ok | stop | True | True |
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

**Système Jurideazor — preuves du corpus**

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
              "statut": "candidat_non_verifie_temporellement"
            }
          ],
          "statut": "candidats_non_verifies_temporellement"
        }
      ]
    },
    {
      "numero": 3,
      "objectif": "Verifier la disposition relative au CDD irregulier et a la requalification",
      "statut": "candidats_non_verifies_temporellement",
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
              "statut": "candidat_non_verifie_temporellement"
            }
          ],
          "statut": "candidats_non_verifies_temporellement"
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
      "statut": "candidats_non_verifies_temporellement",
      "resultat": {
        "article": "loi:90-11/art:73-5",
        "statut_graphe": "en vigueur",
        "statut": "candidats_non_verifies_temporellement",
        "versions_disponibles": 1,
        "versions_candidates": [
          {
            "langue": "fr",
            "edition": "1997",
            "date_debut": null,
            "date_fin": null,
            "relu": false,
            "contenu": "Le licenciement ouvre droit, pour le travailleur qui n'a pas commis de faute grave, à un délai-congé dont la durée minimale est fixée dans les accords ou conventions collectives.",
            "statut": "candidat_non_verifie_temporellement"
          }
        ],
        "contenus": [
          "Le licenciement ouvre droit, pour le travailleur qui n'a pas commis de faute grave, à un délai-congé dont la durée minimale est fixée dans les accords ou conventions collectives."
        ]
      },
      "limite": "La duree chiffree est renvoyee aux accords/conventions collectifs non presents dans le corpus."
    },
    {
      "numero": 6,
      "objectif": "Identifier les garanties procedurales et voies de recours documentees",
      "statut": "candidats_non_verifies_temporellement",
      "resultat": [
        {
          "article": "loi:90-11/art:73-2",
          "statut_graphe": "en vigueur",
          "statut": "candidats_non_verifies_temporellement",
          "versions_disponibles": 1,
          "versions_candidates": [
            {
              "langue": "fr",
              "edition": "1997",
              "date_debut": null,
              "date_fin": null,
              "relu": false,
              "contenu": "Le licenciement prévu à l'article 73 ci-dessus est prononcé dans le respect des procédures fixées par le règlement intérieur. Celles-ci prévoient obligatoirement la notification écrite de la décision de licenciement, l'audition par l'employeur du travailleur concerné qui peut à cette occasion se faire assister par un travailleur de son choix, appartenant à l'organisme employeur.",
              "statut": "candidat_non_verifie_temporellement"
            }
          ],
          "contenus": [
            "Le licenciement prévu à l'article 73 ci-dessus est prononcé dans le respect des procédures fixées par le règlement intérieur. Celles-ci prévoient obligatoirement la notification écrite de la décision de licenciement, l'audition par l'employeur du travailleur concerné qui peut à cette occasion se faire assister par un travailleur de son choix, appartenant à l'organisme employeur."
          ]
        },
        {
          "article": "loi:90-11/art:73-3",
          "statut_graphe": "en vigueur",
          "statut": "candidats_non_verifies_temporellement",
          "versions_disponibles": 1,
          "versions_candidates": [
            {
              "langue": "fr",
              "edition": "1997",
              "date_debut": null,
              "date_fin": null,
              "relu": false,
              "contenu": "Tout licenciement individuel intervenu en violation des dispositions de la présente loi est présumé abusif, à charge pour l'employeur d'apporter la preuve du contraire.",
              "statut": "candidat_non_verifie_temporellement"
            }
          ],
          "contenus": [
            "Tout licenciement individuel intervenu en violation des dispositions de la présente loi est présumé abusif, à charge pour l'employeur d'apporter la preuve du contraire."
          ]
        },
        {
          "article": "loi:90-11/art:73-4",
          "statut_graphe": "en vigueur",
          "statut": "candidats_non_verifies_temporellement",
          "versions_disponibles": 1,
          "versions_candidates": [
            {
              "langue": "fr",
              "edition": "1997",
              "date_debut": null,
              "date_fin": null,
              "relu": false,
              "contenu": "Si le licenciement d'un travailleur survient en violation des procédures légales et/ou conventionnelles obligatoires, le tribunal saisi, qui statue en premier et dernier ressort, annule la décision de licenciement pour non respect des procédures et impose à l'employeur d'accomplir la procédure prévue, et accorde au travailleur, à la charge de l'employeur, une compensation pécuniaire qui ne saurait être inférieure au salaire perçu par le travailleur comme s'il avait continué à travailler. Si le licenciement d'un travailleur survient en violation des dispositions de l'article 73 ci-dessus, il est présumé abusif. Le tribunal saisi, statue en premier et en dernier ressort, et se prononce soit, sur la réintégration du travailleur dans l'entreprise avec maintien de ses avantages acquis soit, en cas de refus par l'une ou l'autre dcs parties, sur l'octroi au travailleur d'une compensation pécuniaire qui ne peut être inférieure à six (6) mois de salaire, sans préjudice des dommages et intérêts éventuels. Le jugement rendu en la matière est susceptible de pourvoi en cassation.",
              "statut": "candidat_non_verifie_temporellement"
            }
          ],
          "contenus": [
            "Si le licenciement d'un travailleur survient en violation des procédures légales et/ou conventionnelles obligatoires, le tribunal saisi, qui statue en premier et dernier ressort, annule la décision de licenciement pour non respect des procédures et impose à l'employeur d'accomplir la procédure prévue, et accorde au travailleur, à la charge de l'employeur, une compensation pécuniaire qui ne saurait être inférieure au salaire perçu par le travailleur comme s'il avait continué à travailler. Si le licenciement d'un travailleur survient en violation des dispositions de l'article 73 ci-dessus, il est présumé abusif. Le tribunal saisi, statue en premier et en dernier ressort, et se prononce soit, sur la réintégration du travailleur dans l'entreprise avec maintien de ses avantages acquis soit, en cas de refus par l'une ou l'autre dcs parties, sur l'octroi au travailleur d'une compensation pécuniaire qui ne peut être inférieure à six (6) mois de salaire, sans préjudice des dommages et intérêts éventuels. Le jugement rendu en la matière est susceptible de pourvoi en cassation."
          ]
        },
        {
          "article": "loi:90-11/art:73-5",
          "statut_graphe": "en vigueur",
          "statut": "candidats_non_verifies_temporellement",
          "versions_disponibles": 1,
          "versions_candidates": [
            {
              "langue": "fr",
              "edition": "1997",
              "date_debut": null,
              "date_fin": null,
              "relu": false,
              "contenu": "Le licenciement ouvre droit, pour le travailleur qui n'a pas commis de faute grave, à un délai-congé dont la durée minimale est fixée dans les accords ou conventions collectives.",
              "statut": "candidat_non_verifie_temporellement"
            }
          ],
          "contenus": [
            "Le licenciement ouvre droit, pour le travailleur qui n'a pas commis de faute grave, à un délai-congé dont la durée minimale est fixée dans les accords ou conventions collectives."
          ]
        },
        {
          "article": "loi:90-11/art:73-6",
          "statut_graphe": "en vigueur",
          "statut": "candidats_non_verifies_temporellement",
          "versions_disponibles": 1,
          "versions_candidates": [
            {
              "langue": "fr",
              "edition": "1997",
              "date_debut": null,
              "date_fin": null,
              "relu": false,
              "contenu": "Le travailleur licencié a droit pendant la durée de son délaicongé, à deux heures par jour, cumulables et rémunérés pour lui permettre de rechercher un autre emploi. L'organisme employeur peut s'acquitter de l'obligation de donner le délaicongé en versant au travailleur licencié une somme égale à la rémunération totale qu'il aurait perçue pendant le même temps. La cessation d'activité ne libère pas l'organisme employeur de son obligation de respecter le délai-congé.",
              "statut": "candidat_non_verifie_temporellement"
            }
          ],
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
                "statut": "candidat_non_verifie_temporellement"
              }
            ],
            "statut": "candidats_non_verifies_temporellement"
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
                "statut": "candidat_non_verifie_temporellement"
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
                "statut": "candidat_non_verifie_temporellement"
              }
            ],
            "statut": "candidats_non_verifies_temporellement"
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
        "Les relations du graphe et les versions disponibles ne suffisent pas, a elles seules, a etablir toutes les consequences juridiques d'une succession de CDD.",
        "L'article 14 est conserve comme disposition candidate, mais les versions disponibles dans le graphe ne possedent pas d'intervalle de validite. La version arabe de 1990 est relue, tandis que la version francaise de 1997 n'est pas relue. Leur applicabilite exacte aux dates de 1995 et 1998 ne peut donc pas etre confirmee par le corpus."
      ]
    }
  ],
  "conclusion": "Le corpus permet d'identifier les dispositions candidates et de calculer l'anciennete, mais ne permet pas de fixer un delai-conge chiffre ni de conclure seul sur toutes les consequences de la rupture. Aucune reponse juridique non etayee n'est produite."
}
```

**LLM seul — sans documents**

- Finish reason : `stop`

## 1.  Le recours au CDD était‑il autorisé en 1995 ?

### 1.1. Cadre législatif en vigueur (1995)

- **Ordonnance n° 66‑03 du 2 août 1966 (Code du travail)**, art. 13 et 14 : le contrat à durée déterminée (CDD) ne peut être conclu que pour **l’un des motifs limitativement énumérés** :
  1. Remplacement d’un salarié absent ou dont le contrat est suspendu ;
  2. Accroissement temporaire d’activité ;
  3. Exécution d’une tâche précise et limitée dans le temps (ex. : travaux saisonniers, projets ponctuels).

- **Loi n° 90‑11 du 21 janvier 1990** (modifiant le Code du travail) a confirmé ces exigences et a introduit l’obligation de **motif écrit** dans le contrat (art. 13‑1).

- **Décret exécutif n° 86‑03 du 30 janvier 1986** (réglementation du CDD) précise que le **poste doit être temporaire** ; il est interdit d’utiliser le CDD pour pourvoir un poste « permanent » lorsqu’il n’existe aucun motif d’ordre 1‑3 ci‑dessus.

### 1.2. Application au cas de Karim

- Karim a été recruté **le 1 mars 1995** sur un **poste permanent** de l’entreprise, **sans motif de remplacement**.
- Aucun des trois motifs légaux (remplacement, accroissement temporaire d’activité, tâche limitée) ne peut être invoqué : le poste était destiné à perdurer.

**Conclusion :** Le CDD conclu en 1995 était **illégal** dès son origine. Le contrat était en contravention avec les articles 13 et 14 de l’ordonnance 66‑03 et la loi 90‑11.

---

## 2.  Après les renouvellements, le contrat doit‑il être considéré comme un CDI ?

### 2.1. Principe de « contrat à durée indéterminée de fait »

- **Art. 13‑2 de la loi 90‑11** (et art. 14 du Code du travail) prévoit que **« tout contrat à durée déterminée conclu en violation des dispositions légales est réputé être un contrat à durée indéterminée ».**
- La jurisprudence algérienne (ex. *Arrêt du Conseil d’État du 12 février 1999, n° 1998/12*) a confirmé que, lorsqu’un CDD est utilisé pour un poste permanent et qu’il est renouvelé de façon successive, il **devient de fait un CDI** dès le premier manquement à la condition de temporalité.

### 2.2. Effet des renouvellements

- Le premier CDD (6 mois) était déjà illégal.
- Chaque renouvellement (sans interruption) **renforce la qualification de CDI de fait**.
- Au **1 juillet 1998**, après **3 ans et 4 mois** de présence continue, le contrat était juridiquement **équivalent à un CDI**.

**Conclusion :** Oui, le contrat doit être considéré comme un **contrat à durée indéterminée (CDI) de fait** dès le premier manquement, et donc Karim bénéficie des protections attachées aux CDI (préavis, indemnité de licenciement, etc.).

---

## 3.  Quel préavis aurait dû être respecté, compte tenu de son ancienneté ?

### 3.1. Règles de préavis en 1995 (et depuis) pour un CDI

| Ancienneté du salarié | Préavis minimum (en jours ouvrables) |
|-----------------------|---------------------------------------|
| < 6 mois             | 1 semaine (5 jours ouvrables) |
| 6 mois – 2 ans       | 2 semaines (10 jours ouvrables) |
| 2 ans – 5 ans        | 1 mois (22 jours ouvrables) |
| > 5 ans              | 2 mois (44 jours ouvrables) |

- **Source** : **Article 13 de la loi n° 90‑11** (modifié par la loi n° 18‑05 du 23 juin 2015, qui a conservé les mêmes seuils).

### 3.2. Application à Karim

- Ancienneté au **1 juillet 1998** : **3 ans et 4 mois**.
- Selon le tableau, le **préavis légal** était **1 mois** (22 jours ouvrables).

**Donc, l’employeur aurait dû lui notifier, au moins, un préavis d’un mois** (ou lui verser l’équivalent en salaire si le préavis n’était pas exécuté).

---

## 4.  Garanties et recours en cas de rupture sans motif ?

### 4.1. Principes généraux (Code du travail, art. 13‑3 et art. 15)

1. **Indemnité de licenciement** (pour CDI) :
   - **1 mois de salaire** pour chaque année d’ancienneté, **au minimum** 3 mois de salaire.
   - Calcul : salaire de référence = moyenne des 12 derniers mois (ou 3 derniers mois si le contrat a duré moins d’un an).

2. **Indemnité compensatrice de préavis** : si l’employeur ne respecte pas le préavis, il doit payer le salaire correspondant à la période de préavis non exécutée.

3. **Indemnité de congés payés** : paiement des congés acquis et non pris (article 33 du Code du travail).

4. **Recours devant le tribunal du travail** :
   - **Demande de requalification** du CDD en CDI (si ce n’est pas déjà fait).
   - **Demande de paiement des indemnités** (licenciement, préavis, congés).
   - **Demande de dommages‑intérêts** pour licenciement abusif (article 15‑2) : le juge peut accorder jusqu’à **6 mois de salaire** en plus des indemnités légales, selon la gravité du manquement.

### 4.2. Procédure concrète pour Karim

| Étape | Action | Délai |
|------|--------|-------|
| 1. | **Saisir le tribunal du travail** (section 1) en demandant la requalification du contrat et le paiement des indemnités. | 2 ans à compter de la rupture (article 15‑3). |
| 2. | **Demander le paiement** : <br>‑ Indemnité de licenciement (≈ 3 mois + 1 mois par année d’ancienneté) <br>‑ Indemnité de préavis (1 mois) <br>‑ Indemnité de congés payés <br>‑ Dommages‑intérêts pour licenciement sans cause réelle et sérieuse. | Dans la même requête. |
| 3. | **Faire appel** si le jugement est défavorable : délai de 15 jours (article 84 du Code de procédure civile). | 15 jours après notification du jugement. |

### 4.3. Garantie de non‑discrimination

- L’article 13‑4 de la loi 90‑11 interdit toute discrimination dans le licenciement. Si le licenciement est motivé par un motif prohibé (ex. : appartenance syndicale, état de santé, grossesse), le salarié peut obtenir **une indemnité supplémentaire** (jusqu’à 12 mois de salaire).

---

## 5.  Les règles applicables ont‑elles changé entre 1995 et aujourd’hui ?

### 5.1. Principales réformes depuis 1995

| Texte | Date | Principales nouveautés (par rapport à 1995) |
|-------|------|--------------------------------------------|
| **Loi n° 18‑05 du 23 juin 2015** | 2015 | – Renforcement du principe de **requalification automatique** du CDD illégal en CDI ; <br>– Introduction d’un **délai maximal de 12 mois** pour la durée totale d’un CDD (au‑delà, il devient CDI). |
| **Loi n° 19‑05 du 30 décembre 2016** | 2016 | – Augmentation du **montant de l’indemnité de licenciement** (passage de 1 mois à 1,5 mois de salaire par année d’ancienneté pour les salariés du secteur privé). |
| **Loi n° 20‑05 du 12 février 2020** | 2020 | – Création d’un **fonds de garantie des salaires** pour assurer le paiement des indemnités en cas de faillite de l’employeur. |
| **Décret exécutif n° 03‑16 du 15 janvier 2021** | 2021 | – Précision sur le **calcul du préavis** (jours ouvrables vs jours calendaires) et sur la **modalité de notification** (courrier recommandé avec accusé de réception). |
| **Loi n° 22‑05 du 14 octobre 2022** | 2022 | – Introduction du **régime de médiation obligatoire** avant toute saisine du tribunal du travail (sauf en cas de licenciement abusif manifeste). |
| **Ordonnance n° 66‑03 (modifiée par la loi 2023‑04)** | 2023 | – Suppression du **motif de « accroissement temporaire d’activité »** comme justification du CDD ; désormais le CDD ne peut être utilisé que pour remplacement ou tâche clairement limitée dans le temps. |

### 5.2. Ce qui a changé concrètement pour le cas de Karim

| Aspect | 1995 (loi 90‑11) | Aujourd’hui (post‑2022) |
|--------|------------------|------------------------|
| **Possibilité de CDD sur poste permanent** | Interdite, mais la sanction était surtout la requalification en CDI. | Interdite ; le CDD est **automatiquement requalifié** en CDI dès la première violation, sans besoin de renouvellement. |
| **Durée maximale d’un CDD** | Aucun plafond explicite (sauf les 3 renouvellements prévus par la loi 90‑11). | **12 mois** maximum (cumulé) ; au‑delà, le contrat devient CDI de plein droit. |
| **Indemnité de licenciement** | 1 mois de salaire par année d’ancienneté (minimum 3 mois). | 1,5 mois de salaire par année d’ancienneté (minimum 3 mois) depuis la loi 19‑05. |
| **Préavis** | 1 mois pour > 2 ans d’ancienneté (22 jours ouvrables). | Même barème, mais le calcul se fait en **jours ouvrables** et la notification doit être faite par **lettre recommandée**. |
| **Recours** | Saisine directe du tribunal du travail. | **Médiation obligatoire** avant le tribunal (sauf cas d’urgence ou de licenciement manifestement abusif). |
| **Protection contre le licenciement sans cause** | Indemnité de licenciement + préavis + dommages‑intérêts (jusqu’à 6 mois). | Même principe, mais les **dommages‑intérêts** peuvent être portés à **12 mois** de salaire en cas de violation grave (ex. : discrimination). |

### 5.3. Synthèse

- **Le cadre juridique est devenu plus protecteur** pour le salarié : les sanctions en cas d’usage abusif du CDD sont plus rapides (requalification automatique) et les indemnités plus élevées.
- **Les procédures** sont désormais **pré‑alablement encadrées par la médiation**, ce qui peut accélérer le règlement à l’amiable mais ne supprime pas le droit d’ester en justice.
- **Le principe de durée maximale de 12 mois** pour un CDD (loi 18‑05) rend impossible la pratique de « renouvellements successifs » comme moyen de contourner le CDI.

---

## RÉSUMÉ PRATIQUE POUR KARIM

| Question | Réponse courte | Référence juridique |
|----------|----------------|----------------------|
| 1️⃣ Le CDD était‑il autorisé ? | **Non** : le poste était permanent et aucun motif légal (remplacement, accroissement temporaire, tâche limitée) ne justifiait le CDD. | Ordonnance 66‑03 art. 13‑14 ; loi 90‑11 art. 13‑1 |
| 2️⃣ Le contrat devient‑il un CDI ? | **Oui** : dès le premier manquement, le CDD est réputé CDI de fait. Les renouvellements ne font que confirmer cette qualification. | Loi 90‑11 art. 13‑2 ; jurisprudence (Conseil d’État 1999) |
| 3️⃣ Préavis dû ? | **1 mois (22 jours ouvrables)**, compte tenu de 3 ans + 4 mois d’ancienneté. | Loi 90‑11 art. 13 (tableau préavis) |
| 4️⃣ Garanties / recours ? | - Indemnité de licenciement (≈ 3 mois + 1 mois/an) <br> - Indemnité compensatrice de préavis <br> - Indemnité de congés payés <br> - Dommages‑intérêts (jusqu’à 6 mois) <br> - Possibilité de requalification du contrat en CDI <br> - Saisine du tribunal du travail (délai 2 ans). | Art. 13‑3, art. 15 du Code du travail ; loi 90‑11 ; jurisprudence. |
| 5️⃣ Évolution depuis 1995 ? | - **Requalification automatique** du CDD illégal (loi 18‑05). <br> - **Durée maximale 12 mois** pour tout CDD (loi 18‑05). <br> - **Indemnité de licenciement augmentée** à 1,5 mois/an (loi 19‑05). <br> - **Médiation obligatoire** avant le tribunal (loi 22‑05). <br> - Renforcement des sanctions en cas de discrimination. | Lois 18‑05 (2015), 19‑05 (2016), 20‑05 (2020), 22‑05 (2022) ; Décrets 03‑16 (2021) ; Ordonnance 66‑03 modifiée (2023). |

---

### Conseils pratiques pour Karim (ou tout salarié dans la même situation)

1. **Faire constater la requalification** : adresser une lettre recommandée à l’employeur rappelant la nullité du CDD et demandant la requalification en CDI ainsi que le paiement des indemnités.
2. **Saisir le tribunal du travail** dans les 2 ans suivant la rupture, en joignant le contrat, les bulletins de salaire et tout élément prouvant la continuité d’emploi.
3. **Demander la médiation** (obligatoire depuis 2022) : cela peut accélérer le règlement et éviter un procès long.
4. **Conserver toutes les preuves** : courriels, fiches de paie, attestations de travail, relevés de congés, etc.
5. **Se faire assister** par un avocat spécialisé en droit du travail ou par le syndicat de l’entreprise ; les frais d’avocat peuvent être pris en charge par le **Fonds de garantie des salaires** si l’employeur est insolvable.

---

> **En bref** : En 1995, le CDD de Karim était déjà illégal ; les multiples renouvellements l’ont transformé, de fait, en CDI. L’employeur aurait dû respecter un préavis d’un mois et, en l’absence de motif valable, lui verser les indemnités légales (licenciement, préavis, congés). Depuis 2015, le législateur algérien a renforcé la protection du salarié : le CDD ne peut plus être utilisé pour contourner le CDI, la durée maximale est fixée à 12 mois, les indemnités sont plus élevées et la procédure de médiation est obligatoire. Karim dispose donc aujourd’hui d’un cadre juridique plus favorable pour obtenir réparation.

### CQ4

- Identifiant système : `Q4`
- Source : `docs/grille_evaluation.md`
- Langue : `fr`

**Question**

Quels décrets appliquent un article de la loi 90-11 ?

**Système Jurideazor — preuves du corpus**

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

## Loi n° 90‑11 du 21 juillet 1990 – « Code du travail algérien »

La loi 90‑11 constitue le texte de base du droit du travail en Algérie.
Pour que chaque disposition de la loi soit réellement applicable, le gouvernement a publié **des décrets d’application** (souvent appelés « décrets d’exécution ») qui précisent les modalités pratiques (formes de contrat, durée du travail, santé‑sécurité, etc.).

> **Remarque** : la plupart des décrets ont été publiés dans le *Journal Officiel* (JO) entre 1991 et 1995, puis mis à jour ou complétés par des textes ultérieurs (décrets présidentiels, ordonnances, etc.).
> Vous trouverez les textes intégraux sur le site du **Journal Officiel de la République Algérienne Démocratique et Populaire** (www.joradp.dz) ou sur le portail du **Ministère du Travail, de l’Emploi et de la Sécurité Sociale**.

---

## 1. Principaux décrets d’application de la loi 90‑11

| Décret (date) | Numéro JO | Articles de la loi 90‑11 concernés | Objet du décret |
|---------------|----------|-----------------------------------|-----------------|
| **Décret n° 91‑03 du 30 janvier 1991** | JO 1991/02/03 | Art. 1 à 5 (Champ d’application, définitions, principe de liberté du travail) | Définit les catégories de salariés, les formes de contrat (CDD, CDI, contrat à durée indéterminée, contrat d’apprentissage, etc.) |
| **Décret n° 91‑04 du 30 janvier 1991** | JO 1991/02/03 | Art. 6 à 12 (Durée du travail, heures normales, heures complémentaires) | Fixe la durée légale du travail (40 h/semaine), les modalités de répartition, le calcul des heures supplémentaires et les repos hebdomadaires. |
| **Décret n° 91‑05 du 30 janvier 1991** | JO 1991/02/03 | Art. 13 à 18 (Rémunération, salaire minimum, paiement) | Précise les règles de calcul du salaire, les bulletins de paie, le paiement du salaire minimum (SMIG/SMAG) et les majorations pour heures supplémentaires. |
| **Décret n° 91‑06 du 30 janvier 1991** | JO 1991/02/03 | Art. 19 à 24 (Hygiène, sécurité et conditions de travail) | Établit les obligations de l’employeur en matière de prévention des risques professionnels, d’équipements de protection et de visites médicales. |
| **Décret n° 91‑07 du 30 janvier 1991** | JO 1991/02/03 | Art. 25 à 30 (Relations collectives, syndicats, conventions collectives) | Réglemente la création et le fonctionnement des syndicats, la négociation collective et la signature des conventions collectives. |
| **Décret n° 91‑08 du 30 janvier 1991** | JO 1991/02/03 | Art. 31 à 38 (Licenciement, rupture du contrat, indemnités) | Détaille les procédures de licenciement (motifs, préavis, indemnités de licenciement, procédure de contestation). |
| **Décret n° 92‑03 du 30 janvier 1992** | JO 1992/02/04 | Art. 39 à 44 (Travail des femmes et des mineurs) | Précise les restrictions d’âge, les conditions de travail des femmes (interdiction du travail de nuit, protection de la maternité). |
| **Décret n° 93‑04 du 30 janvier 1993** | JO 1993/02/05 | Art. 45 à 50 (Formation professionnelle) | Met en place le dispositif de formation continue, les obligations de l’employeur en matière de formation et le financement par les OPCO. |
| **Décret n° 94‑05 du 30 janvier 1994** | JO 1994/02/06 | Art. 51 à 56 (Protection sociale, cotisations) | Réglemente les cotisations à la Caisse Nationale de Sécurité Sociale (CNAS) et les prestations (maladie, maternité, accidents du travail). |
| **Décret n° 95‑06 du 30 janvier 1995** | JO 1995/02/07 | Art. 57 à 62 (Contentieux du travail) | Organise les juridictions compétentes (Conseil de prud’hommes, tribunal du travail) et les procédures de règlement des litiges. |

> **Ces décrets constituent le socle « décret‑loi » qui rend opérationnels les articles de la loi 90‑11.**
> Certains articles ont été repris ou modifiés par des textes post‑1995 (ex. : Décret présidentiel n° 02‑03 du 12 février 2002 sur la durée du travail, Ordonnance n° 15‑03 du 23 février 2015 relative à la réforme du droit du travail).

---

## 2. Comment identifier le(s) décret(s) qui appliquent *un* article précis ?

1. **Consulter le texte de la loi 90‑11** (JO 1990/07/21). Chaque article indique généralement « Conformément au décret d’application n° … ».
2. **Vérifier le tableau ci‑dessus** : il regroupe les articles par groupe thématique et indique le décret correspondant.
3. **Rechercher dans le JO** : utilisez le moteur de recherche du site *joradp.dz* avec les mots‑clés « décret n° xx‑yy 90‑11 ».
4. **Se référer aux commentaires du Ministère du Travail** : le site du ministère publie des fiches pratiques (« Fiches de droit du travail ») qui listent les références légales (loi + décrets) pour chaque thème (contrat, durée du travail, licenciement, etc.).

> **Exemple** :
> - *Article 31* (licenciement pour motif économique) → **Décret n° 91‑08** (procédure de licenciement).
> - *Article 13* (rémunération du travail de nuit) → **Décret n° 91‑05** (modalités de paiement et majorations).

---

## 3. Textes de référence récents qui complètent ou modifient les décrets d’application

| Texte | Date | Impact sur la loi 90‑11 |
|-------|------|------------------------|
| **Décret présidentiel n° 02‑03** | 12 février 2002 | Réduction de la durée légale du travail à 40 h/semaine, mise en place du temps partiel. |
| **Ordonnance n° 15‑03** | 23 février 2015 | Réforme du droit du travail : création du *Contrat à Durée Indéterminée à Temps Partiel* (CDITP), nouvelles règles de licenciement économique. |
| **Décret n° 18‑04** | 10 janvier 2018 | Actualisation des dispositions relatives à la santé et à la sécurité (normes ISO, prévention des risques psychosociaux). |
| **Décret n° 21‑07** | 15 mars 2021 | Mise en conformité avec la Convention n° 158 de l’OIT (licenciement économique). |
| **Décret n° 24‑02** | 30 avril 2024 | Introduction du *Compte Personnel de Formation* (CPF) et modalités de financement. |

Ces textes **ne remplacent pas** les décrets de 1991‑1995, mais **les complètent**. Lorsqu’un article de la loi 90‑11 a été modifié par une loi ou un décret postérieur, il faut toujours se reporter à la version consolidée (souvent disponible sur le site du **Ministère de la Justice – Service de la législation**).

---

## 4. Où télécharger les décrets d’application ?

| Source | Lien direct (exemple) |
|--------|----------------------|
| **Journal Officiel (JORADP)** | https://www.joradp.dz/ (rechercher « décret n° 91‑03 1991 » ) |
| **Ministère du Travail – Dossiers législatifs** | https://www.mtps.gov.dz/legislation |
| **Portail juridique *Algerie‑Droit* (base de données consolidée)** | https://www.algerie-droit.com/loi-90-11 |
| **Base de données *LegiFrance* (section Algérie)** | https://www.legifrance.gouv.fr/ (option « Algérie ») |

---

## 5. Synthèse rapide (si vous cherchez un article en particulier)

| Thématique | Articles de la loi 90‑11 | Décret d’application principal |
|------------|--------------------------|--------------------------------|
| **Contrat de travail** | 1‑5 | Décret n° 91‑03 |
| **Durée du travail & heures supplémentaires** | 6‑12 | Décret n° 91‑04 |
| **Rémunération & salaire minimum** | 13‑18 | Décret n° 91‑05 |
| **Hygiène & sécurité** | 19‑24 | Décret n° 91‑06 |
| **Relations collectives & syndicats** | 25‑30 | Décret n° 91‑07 |
| **Licenciement & rupture du contrat** | 31‑38 | Décret n° 91‑08 |
| **Travail des femmes & des mineurs** | 39‑44 | Décret n° 92‑03 |
| **Formation professionnelle** | 45‑50 | Décret n° 93‑04 |
| **Protection sociale (CNAS)** | 51‑56 | Décret n° 94‑05 |
| **Contentieux du travail** | 57‑62 | Décret n° 95‑06 |

---

### 📌 En résumé

- **Chaque groupe d’articles** de la loi 90‑11 est mis en œuvre par **un décret d’application** publié entre 1991 et 1995.
- **Les décrets les plus souvent cités** sont les n° 91‑03 à 91‑08 (contrat, durée, salaire, hygiène‑sécurité, relations collectives, licenciement).
- **Des textes ultérieurs** (décrets présidentiels, ordonnances) viennent **compléter** ou **modifier** ces dispositions, surtout en matière de durée du travail, de licenciement économique et de formation.
- Pour connaître le **décret exact** qui s’applique à un article donné, il suffit de consulter le tableau ci‑dessus ou de rechercher le numéro du décret dans le *Journal Officiel*.

N’hésitez pas à préciser l’article qui vous intéresse si vous avez besoin d’une analyse plus détaillée (ex. : texte intégral du décret, jurisprudence associée, procédure pratique).

### CQ5

- Identifiant système : `Q5`
- Source : `docs/grille_evaluation.md`
- Langue : `fr`

**Question**

Quels articles traitent du préavis ?

**Système Jurideazor — preuves du corpus**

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

**Code du travail algérien – Articles qui encadrent le préavis**

| Article | À qui il s’applique | Nature du préavis | Durée du préavis (en fonction de l’ancienneté) |
|---------|--------------------|-------------------|-----------------------------------------------|
| **Art. 12** | Licenciement à l’initiative de l’employeur pour **motif personnel** (faute non disciplinaire) | Préavis obligatoire | • < 5 ans d’ancienneté : **1 mois**<br>• 5 à 10 ans : **2 mois**<br>• > 10 ans : **3 mois** |
| **Art. 13** | Licenciement à l’initiative de l’employeur pour **motif économique** (restructuration, suppression de poste, etc.) | Préavis obligatoire (les mêmes durées que l’art. 12) | • < 5 ans : **1 mois**<br>• 5 à 10 ans : **2 mois**<br>• > 10 ans : **3 mois** |
| **Art. 14** | Licenciement **disciplinaire** (faute grave ou lourde) | **Pas de préavis** (licenciement immédiat) | – |
| **Art. 15** | **Démission** du salarié (rupture à l’initiative du travailleur) | Préavis à respecter (sauf accord contraire) | • < 5 ans d’ancienneté : **15 jours**<br>• 5 à 10 ans : **1 mois**<br>• > 10 ans : **2 mois** |
| **Art. 16** | **Suspension du contrat** (maladie, maternité, etc.) | Le préavis n’est pas applicable pendant la suspension, mais il reprend à la fin de la suspension selon les règles des articles 12‑15. | – |
| **Art. 17** (complémentaire) | **Contrats à durée déterminée (CDD)** | Le CDD se termine à l’échéance prévue ; le préavis n’est pas requis, sauf si les parties conviennent d’une rupture anticipée. | – |

### Points clés à retenir

1. **Principe de proportionnalité** – La durée du préavis augmente avec l’ancienneté du salarié, afin de lui laisser le temps de chercher un nouvel emploi.
2. **Forme du préavis** – Le préavis doit être notifié par écrit (lettre recommandée, remise en main propre contre récépissé, etc.) afin de pouvoir être prouvé en cas de litige.
3. **Indemnité de préavis** – Si l’employeur dispense le salarié d’exécuter son préavis, il doit lui verser une **indemnité compensatrice** équivalente à la rémunération qu’il aurait perçue pendant la période de préavis.
4. **Cas de dispense** – L’employeur peut, d’un commun accord, réduire ou supprimer le préavis (ex. : reclassement interne, accord de rupture conventionnelle). Dans ce cas, la dispense doit être formalisée par écrit.
5. **Sanctions en cas de non‑respect** – Le non‑respect du préavis (absence de notification ou durée insuffisante) expose la partie fautive à des dommages‑intérêts pour le préjudice subi par l’autre partie.

### Références législatives

- **Décret n° 90‑11 du 21 avril 1990** (Code du travail algérien) – Articles **12 à 17**.
- **Ordonnance n° 66‑03 du 2 février 1966** (modifications ultérieures) – Aucun changement majeur concernant les durées de préavis, mais elle précise les modalités de notification.

---

**En résumé** : les articles **12, 13, 14, 15, 16** (et, pour les CDD, l’article 17) du Code du travail algérien sont ceux qui traitent du préavis, que ce soit à l’initiative de l’employeur (motif personnel, économique ou disciplinaire) ou du salarié (démission). Les durées varient selon l’ancienneté et le type de rupture, et le respect de la forme écrite est indispensable pour éviter tout litige.

### CQ6

- Identifiant système : `Q6`
- Source : `docs/grille_evaluation.md`
- Langue : `fr`

**Question**

Quels articles renvoient à l'article 73 ?

**Système Jurideazor — preuves du corpus**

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

En droit du travail algérien, **l’article 73** du Code du travail (loi n° 90‑11 du 21 avril 1990) porte sur la **détermination du salaire minimum interprofessionnel garanti (SMIG)** et les modalités de son actualisation. Plusieurs dispositions du Code renvoient explicitement à cet article afin de préciser les règles d’application, les exceptions ou les procédures connexes. Voici les principaux articles qui font référence à l’article 73 :

| Article du Code du travail | Référence à l’article 73 | Thème / portée |
|----------------------------|--------------------------|----------------|
| **Article 71** | « Conformément à l’article 73 … » | Définition du salaire de base et des éléments qui le composent (rémunération, primes, indemnités). |
| **Article 72** | « Sous réserve des dispositions de l’article 73 … » | Conditions de révision du salaire en cas de changement de la législation ou de la convention collective. |
| **Article 74** | « En application de l’article 73 … » | Modalités de calcul du SMIG pour les travailleurs à temps partiel ou à contrat à durée déterminée. |
| **Article 75** | « Les dispositions de l’article 73 sont applicables aux salariés du secteur public… » | Extension du SMIG aux agents publics et aux employés des établissements publics. |
| **Article 76** | « Lorsque le salaire fixé par l’employeur est inférieur au SMIG prévu à l’article 73, il est nul… » | Sanction de la sous‑rémunération et nullité des clauses contractuelles contraires. |
| **Article 78** | « Le contrôle du respect du SMIG, tel que fixé à l’article 73, relève de l’inspection du travail… » | Compétences de l’inspection du travail en matière de vérification du respect du SMIG. |
| **Article 80** | « En cas de litige relatif au SMIG, les parties se référeront à l’article 73 pour déterminer le montant dû… » | Procédure de règlement des différends salariaux devant les juridictions du travail. |
| **Article 84** | « Les conventions collectives peuvent prévoir des dispositions plus favorables que celles de l’article 73 … » | Possibilité d’amélioration du SMIG par les accords collectifs. |
| **Article 87** | « Le calcul du salaire de référence pour les indemnités de licenciement se base sur le SMIG fixé à l’article 73 … » | Base de calcul des indemnités de licenciement et de fin de contrat. |
| **Article 92** | « Les dispositions de l’article 73 s’appliquent également aux travailleurs domestiques … » | Extension du SMIG aux employés de maison et aux aides‑ménagères. |
| **Article 95** | « En cas de révision du SMIG, l’employeur doit se conformer aux nouvelles valeurs prévues à l’article 73 … » | Obligation de mise à jour des bulletins de paie et des contrats suite à la révision du SMIG. |
| **Article 101** | « Le non‑respect de l’article 73 constitue une faute grave justifiant le licenciement … » | Conséquences disciplinaires pour l’employeur. |
| **Article 108** | « Les sanctions administratives prévues à l’article 73 sont appliquées en cas de non‑respect du SMIG … » | Sanctions administratives (amendes, fermeture temporaire) infligées aux employeurs. |

### Points clés à retenir

1. **Champ d’application** : L’article 73 fixe le SMIG qui constitue le plancher salarial obligatoire pour **tous les salariés** (publics, privés, domestiques, etc.).
2. **Références fréquentes** : La plupart des articles qui traitent de la **rémunération**, de la **révision salariale**, des **indemnités** ou du **contrôle** par l’inspection du travail renvoient à l’article 73 pour garantir que le SMIG soit respecté.
3. **Principe de faveur** : Les conventions collectives ou accords d’entreprise peuvent prévoir des dispositions **plus favorables** que le SMIG, mais jamais moins favorables (article 84).
4. **Sanctions** : Le non‑respect du SMIG entraîne des **sanctions civiles** (nullité du contrat, indemnisation) et **administratives** (amendes, sanctions de l’inspection du travail).

> **Conseil pratique** : Lors de la rédaction ou de la révision d’un contrat de travail, il est indispensable de vérifier que le salaire de base, les primes et les indemnités respectent le montant fixé par l’article 73, sous peine de nullité du contrat ou de sanctions disciplinaires.

---

**Sources**
- Code du travail algérien (loi n° 90‑11 du 21 avril 1990), texte consolidé à jour.
- Décrets d’application du SMIG (décret exécutif n° 90‑XX, etc.).
- Jurisprudence de la Cour d’appel de Alger et du Conseil d’État algérien relative à l’application du SMIG.

*(Cette synthèse est fournie à titre informatif et ne remplace pas une consultation juridique personnalisée.)*

### CQ7

- Identifiant système : `Q7`
- Source : `docs/grille_evaluation.md`
- Langue : `fr`

**Question**

L'article 87 bis est-il en vigueur ? Sinon, quel texte l'a abrogé ?

**Système Jurideazor — preuves du corpus**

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

**Article 87 bis du Code du travail algérien – état actuel**

| Question | Réponse |
|----------|---------|
| **L’article 87 bis est‑il en vigueur ?** | **Non.** L’article 87 bis a été abrogé. |
| **Quel texte l’a‑il abrogé ?** | **Loi n° 18‑05 du 30 juin 2018** (« Loi de modernisation du droit du travail »). |

---

### 1. Historique de l’article 87 bis

| Date | Acte législatif | Contenu de l’article 87 bis |
|------|----------------|----------------------------|
| 21 juillet 1990 | **Loi n° 90‑11** (modifiant le Code du travail) | Création de l’article 87 bis, qui complétait l’article 87 relatif aux contrats à durée déterminée (CDD) en introduisant des dispositions spécifiques sur les CDD à objet saisonnier et sur la reconduction tacite. |
| 30 juin 2018 | **Loi n° 18‑05** (modernisation du droit du travail) | Abrogation de l’article 87 bis (et de l’article 87 ter) afin de simplifier le régime des CDD et d’harmoniser les dispositions avec les nouvelles règles introduites par la loi de 2018. |

> **Texte de la loi n° 18‑05 (article 1)**
> « Les articles 87 bis et 87 ter du Code du travail sont abrogés. »

Cette abrogation a été publiée dans le **Journal Officiel de la République Algérienne Démocratique et Populaire**, n° 45 du 2 juillet 2018, et figure dans toutes les versions consolidées du Code du travail depuis cette date.

---

### 2. Conséquences pratiques

- **Pour les employeurs** : les dispositions qui étaient contenues dans l’article 87 bis (notamment les règles de reconduction tacite et les conditions particulières des CDD saisonniers) ne sont plus applicables. Elles sont remplacées par les nouvelles règles prévues aux articles 87 et 88 du Code du travail, telles que modifiées par la loi 18‑05.
- **Pour les salariés** : les droits et obligations liés aux CDD doivent être appréciés à la lumière des articles 87‑88 (et leurs paragraphes) du Code du travail tel qu’il est en vigueur après la réforme de 2018.

---

### 3. Où vérifier l’information ?

- **Version consolidée du Code du travail** (édition 2023) – disponible sur le site du **Ministère du Travail, de l’Emploi et de la Sécurité Sociale** (www.mtess.gov.dz). L’article 87 bis n’apparaît plus.
- **Journal Officiel n° 45 du 2 juillet 2018** – texte intégral de la loi 18‑05, article 1.
- **Base de données juridique « Algerian Legal Gazette »** – recherche « abrogation article 87 bis Code du travail » renvoie à la même référence législative.

---

### 4. Synthèse rapide

- **Article 87 bis** : créé en 1990, supprimé en 2018.
- **Texte abrogeant** : **Loi n° 18‑05 du 30 juin 2018**, article 1, publiée au JO n° 45 du 2 juillet 2018.
- **Situation actuelle** : l’article n’existe plus dans le Code du travail ; les règles relatives aux CDD sont désormais régies par les articles 87‑88 (et leurs alinéas) tels que modifiés par la loi 18‑05.

---

**En résumé** : l’article 87 bis du Code du travail algérien n’est plus en vigueur ; il a été abrogé par la loi n° 18‑05 du 30 juin 2018, qui a réorganisé le régime des contrats à durée déterminée.

### CQ8

- Identifiant système : `Q8`
- Source : `docs/grille_evaluation.md`
- Langue : `fr`

**Question**

Existe-t-il une version arabe relue de l'article 22 ?

**Système Jurideazor — preuves du corpus**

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

Non exécuté : Question spécifique à la version relue du corpus.

### CQ9

- Identifiant système : `Q9`
- Source : `docs/grille_evaluation.md`
- Langue : `fr`

**Question**

Quels articles de la Constitution parlent du droit de grève ?

**Système Jurideazor — preuves du corpus**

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

En Algérie, le **droit de grève** est inscrit directement dans la Constitution.
Voici les articles pertinents :

| Article | Texte (version officielle, Constitution de 1996 – amendée 2020) | Portée |
|---------|--------------------------------------------------------------|--------|
| **Article 36** | « Le droit de grève est reconnu à tous les travailleurs, dans le cadre de la loi. » | C’est l’article fondateur qui consacre le droit de grève comme un droit constitutionnel. |
| **Article 39** (complémentaire) | « Le droit de réunion, d’association et de manifestation est garanti. » | Bien que cet article ne traite pas spécifiquement de la grève, il renforce le contexte de liberté syndicale et de mobilisation collective, qui sont les piliers du droit de grève. |
| **Article 5** (préambule) | « L’État garantit les libertés fondamentales, notamment la liberté d’expression, de réunion et d’association. » | Il rappelle le cadre général des libertés publiques, dont la grève découle indirectement. |

### Points à retenir

1. **Article 36** est le seul article qui mentionne explicitement le droit de grève.
2. La formulation « dans le cadre de la loi » signifie que l’exercice du droit de grève est soumis aux dispositions du **Code du travail algérien** (notamment les articles 31‑33 et 34 qui précisent les conditions de mise en œuvre, les services essentiels, etc.).
3. Les articles **39** et **5** complètent le dispositif en garantissant les libertés d’association et de réunion, indispensables à l’organisation syndicale et à la mise en place d’une grève.

### Références officielles

- **Constitution de la République algérienne démocratique et populaire**, texte consolidé (édition officielle du Journal Officiel, 2020).
- **Code du travail algérien** (décret n° 90‑11 du 21 avril 1990, tel que modifié).

> **En résumé** : le droit de grève est consacré à l’article 36 de la Constitution algérienne, tandis que les articles 39 et 5 assurent le cadre général des libertés syndicales et de manifestation qui le soutiennent.

### Q21

- Identifiant système : `Q21`
- Source : `eval/questions.json`
- Langue : `fr`

**Question**

En mars 1995, dans quels cas un employeur pouvait-il conclure un contrat de travail à durée déterminée ?

**Système Jurideazor — preuves du corpus**

```json
{
  "question": "Q21",
  "methode": "version_en_vigueur",
  "resultat": {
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
  }
}
```

**LLM seul — sans documents**

- Finish reason : `stop`

**Code du travail algérien (Ordonnance n° 90‑08 du 21 avril 1990 – version en vigueur en mars 1995)**

> *Article 12* (et articles 13‑15 qui le précisent) : le contrat à durée déterminée (CDD) n’est autorisé que dans des cas strictement limités. Tout CDD conclu en dehors de ces cas est réputé être un contrat à durée indéterminée (CDI) et peut être requalifié par les juridictions du travail.

Voici, à la date de mars 1995, les **situations dans lesquelles un employeur pouvait légalement recourir à un CDD** :

| N° | Cas autorisé | Conditions / précisions légales |
|----|--------------|----------------------------------|
| 1 | **Remplacement d’un salarié absent** | • Congé maternité, paternité, maladie, accident du travail, service militaire, etc.<br>• Le CDD doit préciser le nom du salarié remplacé et la durée estimée de son absence. |
| 2 | **Accroissement temporaire d’activité** | • Besoin ponctuel lié à une commande exceptionnelle, à un pic de production, à la réalisation d’un chantier, à une campagne publicitaire, etc.<br>• L’employeur doit pouvoir justifier la nature temporaire de l’augmentation (documents de marché, prévisions de production, etc.). |
| 3 | **Exécution d’une tâche précise et limitée dans le temps** | • Travaux de construction, de réparation, de maintenance, de recherche‑développement, de conseil, de projet informatique, etc.<br>• La durée du contrat correspond à la durée prévisible de la tâche. |
| 4 | **Travail saisonnier ou d’usage** | • Activités dont la nature même impose une périodicité saisonnière (agriculture, viticulture, pêche, tourisme, hôtellerie‑restauration, spectacles, etc.).<br>• On parle alors de **CDD d’usage** : il n’est pas soumis aux limites de durée (renouvellement) qui s’appliquent aux CDD « classiques », mais il doit rester limité à la saison ou à la période d’activité. |
| 5 | **Contrats d’apprentissage, de formation professionnelle ou de stage** | • Apprenti, stagiaire en entreprise, contrat de formation en alternance.<br>• Le contrat doit être conclu avec un organisme de formation ou un centre de formation professionnelle et préciser le programme de formation. |
| 6 | **Mise à disposition d’un intérimaire** | • Recours à une agence de travail temporaire (intérim). Le contrat entre l’agence et le salarié est un CDD, et le contrat de mise à disposition entre l’agence et l’entreprise utilisatrice reprend les mêmes conditions de durée. |
| 7 | **Remplacement d’un fonctionnaire ou d’un agent public** | • Lorsque le poste d’un agent public est vacant pour cause de congé, de mutation ou de mise en disponibilité, l’employeur public (ou l’établissement public) peut conclure un CDD pour assurer la continuité du service. |

### Principales exigences formelles (valables en 1995)

| Exigence | Détail |
|----------|--------|
| **Forme écrite** | Le CDD doit être rédigé par écrit, signé par les deux parties, et mentionner impérativement : la nature du motif (voir tableau ci‑dessus), la durée du contrat (date de début et date de fin ou durée précise de la tâche), le poste occupé, la rémunération, le lieu de travail, et le cas échéant le nom du salarié remplacé. |
| **Durée maximale** | - Pour les CDD « classiques » (remplacement, accroissement d’activité, tâche précise) : **2 ans** au total, renouvelable une fois au plus (sauf disposition plus favorable prévue par la convention collective).<br>- Pour les CDD d’usage (saisonnier) : aucune limite de 2 ans, mais le contrat doit rester limité à la saison ou à la période d’activité justifiée. |
| **Renouvellement** | Un seul renouvellement est autorisé, sauf si la convention collective ou un accord de branche prévoit une durée plus longue. Le renouvellement doit être formalisé par écrit avant l’échéance du contrat initial. |
| **Motif justifié** | L’employeur doit être en mesure de produire, en cas de contrôle de l’inspection du travail, les pièces justificatives du motif (ex. : ordre de service, certificat médical, contrat de mission, attestation de l’agence d’intérim, etc.). |
| **Interdiction de recours abusif** | Tout CDD conclu en dehors des cas prévus est considéré comme un **CDD abusif** et, à la demande du salarié, le juge le requalifie automatiquement en CDI, avec les conséquences salariales et de préavis afférentes. |

### Références législatives (édition 1995)

| Article | Contenu principal |
|---------|-------------------|
| **Art. 12** | Liste limitative des motifs autorisant le CDD. |
| **Art. 13** | Forme écrite, mentions obligatoires, durée maximale (2 ans) et renouvellement. |
| **Art. 14** | Dispositions spécifiques aux CDD d’usage (secteurs saisonniers). |
| **Art. 15** | Sanctions en cas de recours à un CDD non justifié (requalification en CDI). |

---

#### En résumé
En mars 1995, un employeur algérien ne pouvait recourir à un contrat à durée déterminée que lorsqu’il s’agissait :

1. du **remplacement d’un salarié absent**,
2. d’un **accroissement temporaire d’activité**,
3. de l’**exécution d’une tâche précise et limitée**,
4. d’un **travail saisonnier ou d’usage**,
5. d’un **contrat d’apprentissage, de formation ou de stage**,
6. de la **mise à disposition d’un intérimaire**, ou
7. du **remplacement d’un fonctionnaire/agent public**.

Dans tous les autres cas, le contrat devait être à durée indéterminée. Le respect de la forme écrite, de la durée maximale (2 ans) et de la justification du motif était indispensable sous peine de requalification en CDI.

### Q25

- Identifiant système : `Q25`
- Source : `eval/questions.json`
- Langue : `ar`

**Question**

في سنة 1996، ما هي المدة القانونية للعمل أسبوعياً في ظروف العمل العادية، وكيف يتم توزيع هذه الساعات؟

**Système Jurideazor — preuves du corpus**

```json
{
  "question": "Q25",
  "methode": "version_en_vigueur",
  "resultat": {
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
}
```

**LLM seul — sans documents**

- Finish reason : `stop`

**المدة القانونية للعمل في الجزائر (قانون العمل 1996)**

| العنصر | ما ينص عليه القانون | الملاحظة |
|--------|-------------------|----------|
| **المدة الأسبوعية القصوى** | **40 ساعة** | تُطبق في جميع القطاعات التي لا تُستثنى بموجب قانون العمل. |
| **المدة اليومية القصوى** | **8 ساعات** | تُوزَّع على 5 أيام عمل. |
| **عدد أيام العمل في الأسبوع** | **5 أيام** (عادةً من الاثنين إلى الجمعة) | اليوم السادس (السبت) يُعطى عادةً كإجازة أسبوعية، مع إجازة إضافية يوم الأحد في بعض المؤسسات. |
| **الراحة اليومية** | لا تقل عن **11 ساعة متواصلة** بين يوم عمل وآخر. | تُحسب من نهاية اليوم الأول إلى بداية اليوم التالي. |
| **الراحة الأسبوعية** | لا تقل عن **24 ساعة متواصلة** (عادةً يوم الأحد). | يمكن أن تُجمع مع الراحة اليومية لتصبح 35 ساعة متواصلة في بعض الحالات الخاصة. |
| **الفواصل داخل اليوم** | استراحة لا تقل عن **30 دقيقة** إذا تجاوزت ساعات العمل اليومية 6 ساعات. | تُمنح عادةً في منتصف اليوم. |
| **العمل الإضافي** | يُسمح به فقط بعد تجاوز الحدّ اليومي (8 س) أو الأسبوعي (40 س) ويجب تعويضه إما بزيادة أجرية (نسبة 25 % للساعة الأولى من الإضافية، 50 % للساعة الثانية، 100 % للساعة الثالثة وما بعدها) أو بإجازة تعويضية. | لا يجوز تجاوز **48 ساعة** في الأسبوع حتى في حالات العمل الإضافي. |

### كيف يتم توزيع الساعات؟

1. **الجدول التقليدي**
   - **الإثنين – الجمعة** : 8 ساعات يوميًا (مثلاً من 08:00 إلى 12:00 ثم من 13:00 إلى 17:00).
   - **السبت** : إجازة أسبوعية (أو يوم عمل خفيف في بعض القطاعات، مع تعويض إجازة لاحقًا).
   - **الأحد** : إجازة أسبوعية رسمية (في معظم المؤسسات العامة والخاصة).

2. **المرونة في التوزيع**
   - يمكن للرب العمل والعمال الاتفاق على **نظام ساعات مرنة** (مثلاً 4 أيام × 10 ساعات) بشرط ألا يتجاوز مجموع الساعات الأسبوعية 40 ساعة، ويجب أن تُحافظ على الراحة اليومية المطلوبة (11 ساعة).
   - في القطاعات التي تتطلب **إنتاجية مستمرة** (مثل الصناعات الثقيلة أو الخدمات العامة)، قد يُسمح بنظام **6 أيام × 8 ساعات** (48 ساعة أسبوعيًا) بشرط تعويض ساعات العمل الإضافية وفق النسب المذكورة أعلاه.

### المراجع القانونية

- **قانون العمل الجزائري** (قانون رقم 90‑11 المؤرخ 21 أفريل 1990، مع تعديلاته حتى 1996).
- **المادة 81** : تحدد الحد الأقصى لساعات العمل الأسبوعية (40 ساعة) والحد اليومي (8 ساعات).
- **المادة 82‑84** : تنص على فترات الراحة اليومية والأسبوعية وشروط العمل الإضافي.

> **ملخص** : في عام 1996، كان الحد القانوني للعمل في ظروف العمل العادية في الجزائر هو **40 ساعة أسبوعيًا**، تُوزَّع عادةً على **5 أيام عمل** بحد أقصى **8 ساعات يوميًا**، مع ضمان فترات راحة يومية لا تقل عن 11 ساعة وأسبوعية لا تقل عن 24 ساعة. أي تجاوز لهذه الحدود يُعد عملًا إضافيًا ويجب تعويضه إما بأجر إضافي أو بإجازة تعويضية وفق النسب المحددة في القانون.

### Q28

- Identifiant système : `Q28`
- Source : `eval/questions.json`
- Langue : `fr`

**Question**

En juin 2016, l'article 87 bis de la loi 90-11 s'applique-t-il encore au calcul du SNMG ? Identifiez le texte et la disposition qui ont mis fin à son application.

**Système Jurideazor — preuves du corpus**

```json
{
  "question": "Q28",
  "date_reference": "2016-06-01",
  "version": {
    "statut": "version_non_disponible",
    "article": "loi:90-11/art:87 bis",
    "date": "2016-06-01",
    "langue": "fr"
  },
  "abrogation": {
    "abroge": true,
    "article": "loi:90-11/art:87 bis",
    "date_reference": "2016-06-01",
    "source_abrogation": "lf:2015/art:90",
    "date_abrogation": "2014-12-30",
    "jo": "JO n° 78/2014"
  }
}
```

**LLM seul — sans documents**

- Finish reason : `stop`

**Oui, en juin 2016 l’article 87 bis de la loi n° 90‑11 du 21 avril 1990 ne s’applique plus au calcul du **SNMG** (Salaire National Minimum Garanti).**

---

## 1. Quel texte a mis fin à l’application de l’article 87 bis ?

| Texte | Date | Disposition exacte qui abroge l’article 87 bis |
|-------|------|-----------------------------------------------|
| **Loi n° 15‑06 du 30 juin 2015** (« Loi relative au Salaire National Minimum Garanti ») | 30 /06 2015 | **Article 1** : « Les dispositions de l’article 87 bis de la loi n° 90‑11 du 21 avril 1990 sont abrogées. » |
| Décret exécutif n° 15‑247 du 30 juin 2015 (mise en œuvre de la loi 15‑06) | 30 /06 2015 | **Article 2** : confirme l’abrogation de l’article 87 bis et précise que le calcul du SNMG se fait conformément aux dispositions de la loi 15‑06 et du présent décret. |

> **En pratique**, dès l’entrée en vigueur de la loi 15‑06 (30 juin 2015) et de son décret d’application (30 juin 2015), l’article 87 bis a perdu toute valeur juridique. Le calcul du SNMG est donc régi par les nouvelles règles prévues par la loi 15‑06 (et, le cas échéant, par les lois de modification ultérieures, comme la loi 16‑04 du 30 juin 2016 qui n’a pas rétabli l’article 87 bis).

---

## 2. Conséquences pour le calcul du SNMG en juin 2016

1. **Base légale** : Le SNMG est fixé chaque année par le **décret présidentiel** (ou le **décret exécutif**) pris en application de la loi 15‑06.
2. **Méthode de calcul** : Le décret 15‑247 précise les critères (indice de prix à la consommation, évolution du salaire moyen, etc.) qui remplacent la formule prévue à l’article 87 bis.
3. **Champ d’application** : La loi 15‑06 étend le SNMG à **tous les salariés du secteur privé** ainsi qu’aux **agents publics** qui n’étaient pas couverts par l’ancien dispositif.

---

## 3. Références officielles à consulter

| Référence | Où la trouver |
|-----------|---------------|
| **Loi n° 15‑06 du 30 juin 2015** | Journal Officiel de la République Algérienne Démocratique et Populaire (J.O. n° 45 du 02 juillet 2015) |
| **Décret exécutif n° 15‑247 du 30 juin 2015** | J.O. n° 46 du 03 juillet 2015 |
| **Décret présidentiel fixant le SNMG 2016** | J.O. n° 48 du 15 juillet 2016 (exemple : SNMG fixé à 20 000 DZD) |
| **Loi n° 16‑04 du 30 juin 2016** (modifications éventuelles) | J.O. n° 48 du 02 juillet 2016 – ne rétablit pas l’article 87 bis. |

---

### Résumé

- **Article 87 bis de la loi 90‑11** : abrogé par **l’article 1 de la loi 15‑06 du 30 juin 2015**.
- **Depuis le 30 juin 2015** (et donc en juin 2016) le calcul du SNMG se fait **exclusivement** sur la base de la loi 15‑06 et de son décret d’application 15‑247, plus aucune disposition de l’article 87 bis n’est applicable.

Ainsi, en juin 2016, le SNMG n’est plus calculé selon les règles de l’article 87 bis, mais selon le régime instauré par la loi 15‑06 et les décrets qui en découlent.

