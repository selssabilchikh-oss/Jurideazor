# Ã‰valuation du raisonnement â€” Jurideazor

- ModÃ¨le LLM seul : `openai/gpt-oss-120b`
- Version du prompt : `eval-raisonnement-v2`
- Version du cache systÃ¨me : `systeme-v4`
- DerniÃ¨re exÃ©cution : `system-only`
- Date : 2026-12-10T13:16:01
- Questions : 10
- Questions systÃ¨me : 10
- Questions LLM seul : 9
- LLM seul : aucun document fourni
- Point d'entrÃ©e systÃ¨me : `chaine_karim() / question_competence() / version_en_vigueur() / est_abroge()`

| Question | Langue | MÃ©thode systÃ¨me | SystÃ¨me | LLM seul | Finish reason |
|---|---|---|---|---|---|
| KARIM | fr | raisonnement juridique | ok | ok | stop |
| CQ4 | fr | raisonnement juridique | ok | ok | stop |
| CQ5 | fr | raisonnement juridique | ok | ok | stop |
| CQ6 | fr | raisonnement juridique | ok | ok | stop |
| CQ7 | fr | raisonnement juridique | ok | ok | stop |
| CQ8 | fr | raisonnement juridique | ok | non_applicable |  |
| CQ9 | fr | raisonnement juridique | ok | ok | stop |
| Q21 | fr | version_en_vigueur | ok | ok | stop |
| Q25 | ar | version_en_vigueur | ok | ok | stop |
| Q28 | fr | verification_abrogation | ok | ok | stop |

## RÃ©ponses dÃ©taillÃ©es

### KARIM

**Langue :** fr

**MÃ©thode systÃ¨me :** raisonnement juridique

**Question**

En droit du travail algÃ©rien : Karim a Ã©tÃ© recrutÃ© le 1er mars 1995 en CDD de 6 mois sur un poste
permanent de l'entreprise (pas pour un remplacement). Son contrat a Ã©tÃ©
renouvelÃ© plusieurs fois sans interruption. Le 1er juillet 1998, aprÃ¨s
3 ans et 4 mois, son employeur met fin au contrat du jour au lendemain,
sans prÃ©avis et sans motif Ã©crit.

1. Le recours au CDD Ã©tait-il autorisÃ© dans ce cas, selon les textes en
   vigueur en 1995 ?
2. AprÃ¨s les renouvellements, le contrat doit-il Ãªtre considÃ©rÃ© comme
   un CDI ?
3. Quel prÃ©avis aurait dÃ» Ãªtre respectÃ©, compte tenu de son anciennetÃ© ?
4. Quelles garanties et quels recours prÃ©voient les textes en cas de
   rupture sans motif ?
5. Les rÃ¨gles applicables ont-elles changÃ© entre 1995 et aujourd'hui ?
   Si oui, par quels textes ?

**SystÃ¨me Jurideazor**

```text
{
  "methode": "chaine_karim",
  "resultat": {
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
                "jo": "JO nÂ° 17 du 25/04/1990",
                "contenu": "ÙŠÙ…ÙƒÙ† Ø§Ø¨Ø±Ø§Ù… Ø¹Ù‚Ø¯ Ø§Ù„Ø¹Ù…Ù„ Ù„Ù…Ø¯Ø© Ù…Ø­Ø¯ÙˆØ¯Ø© Ø¨Ø§Ù„ØªÙˆÙ‚ÙŠØª Ø§Ù„ÙƒØ§Ù…Ù„ Ø£Ùˆ Ø§Ù„ØªÙˆÙ‚ÙŠØª Ø§Ù„Ø¬Ø²Ø¦ÙŠ ÙÙŠ Ø§Ù„Ø­Ø§Ù„Ø§Øª Ø§Ù„Ù…Ù†ØµÙˆØµ Ø¹Ù„ÙŠÙ‡Ø§ ØµØ±Ø§Ø­Ø© Ø£Ø¯Ù†Ø§Ù‡ : -Ø¹Ù†Ø¯Ù…Ø§ ÙŠÙˆØ¸Ù Ø§Ù„Ø¹Ø§Ù…Ù„ Ù„ØªÙ†ÙÙŠØ° Ø¹Ù…Ù„ Ù…Ø±ØªØ¨Ø· Ø¨Ø¹Ù‚ÙˆØ¯ Ø§Ø´ØºØ§Ù„ Ø£Ùˆ Ø®Ø¯Ù…Ø§Øª ØºÙŠØ± Ù…ØªØ¬Ø¯Ø¯Ø©ØŒ -Ø¹Ù†Ø¯Ù…Ø§ ÙŠØªØ¹Ù„Ù‚ Ø§Ù„Ø§Ù…Ø± Ø¨Ø§Ø³ØªØ®Ù„Ø§Ù Ø¹Ø§Ù…Ù„ Ù…Ø«Ø¨Øª ÙÙŠ Ù…Ù†ØµØ¨ ØªØºÙŠØ¨ Ø¹Ù†Ù‡ Ù…Ø¤Ù‚ØªØ§ØŒ ÙˆÙŠØ¬Ø¨ Ø¹Ù„Ù‰ Ø§Ù„Ù…Ø³ØªØ®Ø¯Ù… Ø£Ù† ÙŠØ­ØªÙØ¸ Ø¨Ù…Ù†ØµØ¨ Ø§Ù„Ø¹Ù…Ù„ Ù„ØµØ§Ø­Ø¨Ù‡ØŒ -Ø¹Ù†Ø¯Ù…Ø§ ÙŠØªØ·Ù„Ø¨ Ø§Ù„Ø§Ù…Ø± Ù…Ù† Ø§Ù„Ù‡ÙŠØ¦Ø© Ø§Ù„Ù…Ø³ØªØ®Ø¯Ù…Ø© Ø§Ø¬Ø±Ø§Ø¡ Ø§Ø´ØºØ§Ù„ Ø¯ÙˆØ±ÙŠØ© Ø°Ø§Øª Ø·Ø§Ø¨Ø¹ Ù…ØªÙ‚Ø·Ø¹ØŒ - Ø¹Ù†Ø¯Ù…Ø§ ÙŠØ¨Ø±Ø± Ø°Ù„Ùƒ ØªØ²Ø§ÙŠØ¯ Ø§Ù„Ø¹Ù…Ù„ Ø£Ùˆ Ø£Ø³Ø¨Ø§Ø¨ Ù…ÙˆØ³Ù…ÙŠØ© ÙˆÙŠØ¨ÙŠÙ† Ø¨Ø¯Ù‚Ø© Ø¹Ù‚Ø¯ Ø§Ù„Ø¹Ù…Ù„ØŒ ÙÙŠ Ø¬Ù…ÙŠØ¹ Ù‡Ø°Ù‡ Ø§Ù„Ø­Ø§Ù„Ø§ØªØŒ Ù…Ø¯Ø© Ø¹Ù„Ø§Ù‚Ø© Ø§Ù„Ø¹Ù…Ù„ ÙˆØ£Ø³Ø¨Ø§Ø¨ Ø§Ù„Ù…Ø¯Ø© Ø§Ù„Ù…Ù‚Ø±Ø±Ø©.",
                "relu": null,
                "statut": "disponible"
              },
              {
                "langue": "fr",
                "edition": null,
                "date_debut": "1990-04-25",
                "date_fin": "1996-07-10",
                "texte_source": "loi:90-11",
                "jo": "JO nÂ° 17 du 25/04/1990",
                "contenu": "Le contrat de travail peut Ãªtre conclu pour une durÃ©e dÃ©terminÃ©e, Ã  temps plein ou partiel, dans les cas expressÃ©ment prÃ©vus ci-aprÃ¨s : â€” lorsque le travailleur est recrutÃ© pour l'exÃ©cution d'un travail liÃ© Ã  des contrats de travaux ou de prestation non renouvelables, â€” lorsqu'il s'agit de remplacer le titulaire d'un poste qui s'absente temporairement et au profit duquel l'employeur est tenu de conserver le poste de travail, â€” lorsqu'il s'agit pour l'organisme employeur d'effectuer des travaux pÃ©riodiques Ã  caractÃ¨re discontinu, â€” lorsqu'un surcroÃ®t de travail, ou lorsque des motifs saisonniers le justifient. Dans l'ensemble de ces cas, le contrat de travail prÃ©cisera la durÃ©e de la relation de travail ainsi que les motifs de la durÃ©e arrÃªtÃ©e.",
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
                "texte_source": "JO nÂ° 17/1990, Ã©dition arabe (OCR : loi_90_11_ar_v2_300dpi.txt)",
                "jo": null,
                "contenu": "ÙŠØ¹ØªØ¨Ø± Ø¹Ù‚Ø¯ Ø§Ù„Ø¹Ù…Ù„ Ø§Ù„Ù…Ø¨Ø±Ù… Ù„Ù…Ø¯Ø© Ù…Ø­Ø¯ÙˆØ¯Ø© Ù…Ø­Ø¯ÙˆØ¯Ø© Ø®Ù„Ø§ÙØ§ Ù„Ù…Ø§ ØªÙ†Øµ Ø¹Ù„ÙŠÙ‡ Ø£Ø­ÙƒØ§Ù… Ù‡Ø°Ø§ Ø§Ù„Ù‚Ø§Ù†ÙˆÙ†, Ø¹Ù‚Ø¯ Ø¹Ù…Ù„ Ù„Ù…Ø¯Ø© ØºÙŠØ± Ù…Ø­Ø¯ÙˆØ¯Ø©, Ø¯ÙˆÙ† Ø§Ù„Ø§Ø®Ù„Ø§Ù„ Ø¨Ø§Ù„Ø§Ø­ÙƒØ§Ù… Ø§Ù„Ø§Ø®Ø±Ù‰ Ø§Ù„ÙˆØ§Ø±Ø¯Ø© ÙÙŠ Ø§Ù„Ù‚Ø§Ù†ÙˆÙ†.",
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
                "texte_source": "JO nÂ° 17/1990, Ã©dition arabe (OCR : loi_90_11_ar_v2_300dpi.txt)",
                "jo": null,
                "contenu": "ÙŠØ¹ØªØ¨Ø± Ø¹Ù‚Ø¯ Ø§Ù„Ø¹Ù…Ù„ Ø§Ù„Ù…Ø¨Ø±Ù… Ù„Ù…Ø¯Ø© Ù…Ø­Ø¯ÙˆØ¯Ø© Ù…Ø­Ø¯ÙˆØ¯Ø© Ø®Ù„Ø§ÙØ§ Ù„Ù…Ø§ ØªÙ†Øµ Ø¹Ù„ÙŠÙ‡ Ø£Ø­ÙƒØ§Ù… Ù‡Ø°Ø§ Ø§Ù„Ù‚Ø§Ù†ÙˆÙ†, Ø¹Ù‚Ø¯ Ø¹Ù…Ù„ Ù„Ù…Ø¯Ø© ØºÙŠØ± Ù…Ø­Ø¯ÙˆØ¯Ø©, Ø¯ÙˆÙ† Ø§Ù„Ø§Ø®Ù„Ø§Ù„ Ø¨Ø§Ù„Ø§Ø­ÙƒØ§Ù… Ø§Ù„Ø§Ø®Ø±Ù‰ Ø§Ù„ÙˆØ§Ø±Ø¯Ø© ÙÙŠ Ø§Ù„Ù‚Ø§Ù†ÙˆÙ†.",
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
            "Le licenciement ouvre droit, pour le travailleur qui n'a pas commis de faute grave, Ã  un dÃ©lai-congÃ© dont la durÃ©e minimale est fixÃ©e dans les accords ou conventions collectives."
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
              "Le licenciement prÃ©vu Ã  l'article 73 ci-dessus est prononcÃ© dans le respect des procÃ©dures fixÃ©es par le rÃ¨glement intÃ©rieur. Celles-ci prÃ©voient obligatoirement la notification Ã©crite de la dÃ©cision de licenciement, l'audition par l'employeur du travailleur concernÃ© qui peut Ã  cette occasion se faire assister par un travailleur de son choix, appartenant Ã  l'organisme employeur."
            ]
          },
          {
            "article": "loi:90-11/art:73-3",
            "statut_graphe": "en vigueur",
            "versions_disponibles": 1,
            "contenus": [
              "Tout licenciement individuel intervenu en violation des dispositions de la prÃ©sente loi est prÃ©sumÃ© abusif, Ã  charge pour l'employeur d'apporter la preuve du contraire."
            ]
          },
          {
            "article": "loi:90-11/art:73-4",
            "statut_graphe": "en vigueur",
            "versions_disponibles": 1,
            "contenus": [
              "Si le licenciement d'un travailleur survient en violation des procÃ©dures lÃ©gales et/ou conventionnelles obligatoires, le tribunal saisi, qui statue en premier et dernier ressort, annule la dÃ©cision de licenciement pour non respect des procÃ©dures et impose Ã  l'employeur d'accomplir la procÃ©dure prÃ©vue, et accorde au travailleur, Ã  la charge de l'employeur, une compensation pÃ©cuniaire qui ne saurait Ãªtre infÃ©rieure au salaire perÃ§u par le travailleur comme s'il avait continuÃ© Ã  travailler. Si le licenciement d'un travailleur survient en violation des dispositions de l'article 73 ci-dessus, il est prÃ©sumÃ© abusif. Le tribunal saisi, statue en premier et en dernier ressort, et se prononce soit, sur la rÃ©intÃ©gration du travailleur dans l'entreprise avec maintien de ses avantages acquis soit, en cas de refus par l'une ou l'autre dcs parties, sur l'octroi au travailleur d'une compensation pÃ©cuniaire qui ne peut Ãªtre infÃ©rieure Ã  six (6) mois de salaire, sans prÃ©judice des dommages et intÃ©rÃªts Ã©ventuels. Le jugement rendu en la matiÃ¨re est susceptible de pourvoi en cassation."
            ]
          },
          {
            "article": "loi:90-11/art:73-5",
            "statut_graphe": "en vigueur",
            "versions_disponibles": 1,
            "contenus": [
              "Le licenciement ouvre droit, pour le travailleur qui n'a pas commis de faute grave, Ã  un dÃ©lai-congÃ© dont la durÃ©e minimale est fixÃ©e dans les accords ou conventions collectives."
            ]
          },
          {
            "article": "loi:90-11/art:73-6",
            "statut_graphe": "en vigueur",
            "versions_disponibles": 1,
            "contenus": [
              "Le travailleur licenciÃ© a droit pendant la durÃ©e de son dÃ©laicongÃ©, Ã  deux heures par jour, cumulables et rÃ©munÃ©rÃ©s pour lui permettre de rechercher un autre emploi. L'organisme employeur peut s'acquitter de l'obligation de donner le dÃ©laicongÃ© en versant au travailleur licenciÃ© une somme Ã©gale Ã  la rÃ©munÃ©ration totale qu'il aurait perÃ§ue pendant le mÃªme temps. La cessation d'activitÃ© ne libÃ¨re pas l'organisme employeur de son obligation de respecter le dÃ©lai-congÃ©."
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
                  "jo": "JO nÂ° 17 du 25/04/1990",
                  "contenu": "ÙŠÙ…ÙƒÙ† Ø§Ø¨Ø±Ø§Ù… Ø¹Ù‚Ø¯ Ø§Ù„Ø¹Ù…Ù„ Ù„Ù…Ø¯Ø© Ù…Ø­Ø¯ÙˆØ¯Ø© Ø¨Ø§Ù„ØªÙˆÙ‚ÙŠØª Ø§Ù„ÙƒØ§Ù…Ù„ Ø£Ùˆ Ø§Ù„ØªÙˆÙ‚ÙŠØª Ø§Ù„Ø¬Ø²Ø¦ÙŠ ÙÙŠ Ø§Ù„Ø­Ø§Ù„Ø§Øª Ø§Ù„Ù…Ù†ØµÙˆØµ Ø¹Ù„ÙŠÙ‡Ø§ ØµØ±Ø§Ø­Ø© Ø£Ø¯Ù†Ø§Ù‡ : -Ø¹Ù†Ø¯Ù…Ø§ ÙŠÙˆØ¸Ù Ø§Ù„Ø¹Ø§Ù…Ù„ Ù„ØªÙ†ÙÙŠØ° Ø¹Ù…Ù„ Ù…Ø±ØªØ¨Ø· Ø¨Ø¹Ù‚ÙˆØ¯ Ø§Ø´ØºØ§Ù„ Ø£Ùˆ Ø®Ø¯Ù…Ø§Øª ØºÙŠØ± Ù…ØªØ¬Ø¯Ø¯Ø©ØŒ -Ø¹Ù†Ø¯Ù…Ø§ ÙŠØªØ¹Ù„Ù‚ Ø§Ù„Ø§Ù…Ø± Ø¨Ø§Ø³ØªØ®Ù„Ø§Ù Ø¹Ø§Ù…Ù„ Ù…Ø«Ø¨Øª ÙÙŠ Ù…Ù†ØµØ¨ ØªØºÙŠØ¨ Ø¹Ù†Ù‡ Ù…Ø¤Ù‚ØªØ§ØŒ ÙˆÙŠØ¬Ø¨ Ø¹Ù„Ù‰ Ø§Ù„Ù…Ø³ØªØ®Ø¯Ù… Ø£Ù† ÙŠØ­ØªÙØ¸ Ø¨Ù…Ù†ØµØ¨ Ø§Ù„Ø¹Ù…Ù„ Ù„ØµØ§Ø­Ø¨Ù‡ØŒ -Ø¹Ù†Ø¯Ù…Ø§ ÙŠØªØ·Ù„Ø¨ Ø§Ù„Ø§Ù…Ø± Ù…Ù† Ø§Ù„Ù‡ÙŠØ¦Ø© Ø§Ù„Ù…Ø³ØªØ®Ø¯Ù…Ø© Ø§Ø¬Ø±Ø§Ø¡ Ø§Ø´ØºØ§Ù„ Ø¯ÙˆØ±ÙŠØ© Ø°Ø§Øª Ø·Ø§Ø¨Ø¹ Ù…ØªÙ‚Ø·Ø¹ØŒ - Ø¹Ù†Ø¯Ù…Ø§ ÙŠØ¨Ø±Ø± Ø°Ù„Ùƒ ØªØ²Ø§ÙŠØ¯ Ø§Ù„Ø¹Ù…Ù„ Ø£Ùˆ Ø£Ø³Ø¨Ø§Ø¨ Ù…ÙˆØ³Ù…ÙŠØ© ÙˆÙŠØ¨ÙŠÙ† Ø¨Ø¯Ù‚Ø© Ø¹Ù‚Ø¯ Ø§Ù„Ø¹Ù…Ù„ØŒ ÙÙŠ Ø¬Ù…ÙŠØ¹ Ù‡Ø°Ù‡ Ø§Ù„Ø­Ø§Ù„Ø§ØªØŒ Ù…Ø¯Ø© Ø¹Ù„Ø§Ù‚Ø© Ø§Ù„Ø¹Ù…Ù„ ÙˆØ£Ø³Ø¨Ø§Ø¨ Ø§Ù„Ù…Ø¯Ø© Ø§Ù„Ù…Ù‚Ø±Ø±Ø©.",
                  "relu": null,
                  "statut": "disponible"
                },
                {
                  "langue": "fr",
                  "edition": null,
                  "date_debut": "1990-04-25",
                  "date_fin": "1996-07-10",
                  "texte_source": "loi:90-11",
                  "jo": "JO nÂ° 17 du 25/04/1990",
                  "contenu": "Le contrat de travail peut Ãªtre conclu pour une durÃ©e dÃ©terminÃ©e, Ã  temps plein ou partiel, dans les cas expressÃ©ment prÃ©vus ci-aprÃ¨s : â€” lorsque le travailleur est recrutÃ© pour l'exÃ©cution d'un travail liÃ© Ã  des contrats de travaux ou de prestation non renouvelables, â€” lorsqu'il s'agit de remplacer le titulaire d'un poste qui s'absente temporairement et au profit duquel l'employeur est tenu de conserver le poste de travail, â€” lorsqu'il s'agit pour l'organisme employeur d'effectuer des travaux pÃ©riodiques Ã  caractÃ¨re discontinu, â€” lorsqu'un surcroÃ®t de travail, ou lorsque des motifs saisonniers le justifient. Dans l'ensemble de ces cas, le contrat de travail prÃ©cisera la durÃ©e de la relation de travail ainsi que les motifs de la durÃ©e arrÃªtÃ©e.",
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
                  "texte_source": "JO nÂ° 17/1990, Ã©dition arabe (OCR : loi_90_11_ar_v2_300dpi.txt)",
                  "jo": null,
                  "contenu": "ÙŠØ¹ØªØ¨Ø± Ø¹Ù‚Ø¯ Ø§Ù„Ø¹Ù…Ù„ Ø§Ù„Ù…Ø¨Ø±Ù… Ù„Ù…Ø¯Ø© Ù…Ø­Ø¯ÙˆØ¯Ø© Ù…Ø­Ø¯ÙˆØ¯Ø© Ø®Ù„Ø§ÙØ§ Ù„Ù…Ø§ ØªÙ†Øµ Ø¹Ù„ÙŠÙ‡ Ø£Ø­ÙƒØ§Ù… Ù‡Ø°Ø§ Ø§Ù„Ù‚Ø§Ù†ÙˆÙ†, Ø¹Ù‚Ø¯ Ø¹Ù…Ù„ Ù„Ù…Ø¯Ø© ØºÙŠØ± Ù…Ø­Ø¯ÙˆØ¯Ø©, Ø¯ÙˆÙ† Ø§Ù„Ø§Ø®Ù„Ø§Ù„ Ø¨Ø§Ù„Ø§Ø­ÙƒØ§Ù… Ø§Ù„Ø§Ø®Ø±Ù‰ Ø§Ù„ÙˆØ§Ø±Ø¯Ø© ÙÙŠ Ø§Ù„Ù‚Ø§Ù†ÙˆÙ†.",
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
                  "jo": "JO nÂ° 43 du 10/07/1996",
                  "contenu": "ÙŠÙ…ÙƒÙ† Ø§Ø¨Ø±Ø§Ù… Ø¹Ù‚Ø¯ Ø§Ù„Ø¹Ù…Ù„ Ù„Ù…Ø¯Ø© Ù…Ø­Ø¯ÙˆØ¯Ø© Ø¨Ø§Ù„ØªÙˆÙ‚ÙŠØª Ø§Ù„ÙƒØ§Ù…Ù„ Ø£Ùˆ Ø§Ù„ØªÙˆÙ‚ÙŠØª Ø§Ù„Ø¬Ø²Ø¦ÙŠ ÙÙŠ Ø§Ù„Ø­Ø§Ù„Ø§Øª Ø§Ù„Ù…Ù†ØµÙˆØµ Ø¹Ù„ÙŠÙ‡Ø§ ØµØ±Ø§Ø­Ø© Ø£Ø¯Ù†Ø§Ù‡ : -Ø¹Ù†Ø¯Ù…Ø§ ÙŠÙˆØ¸Ù Ø§Ù„Ø¹Ø§Ù…Ù„ Ù„ØªÙ†ÙÙŠØ° Ø¹Ù…Ù„ Ù…Ø±ØªØ¨Ø· Ø¨Ø¹Ù‚ÙˆØ¯ Ø§Ø´ØºØ§Ù„ Ø£Ùˆ Ø®Ø¯Ù…Ø§Øª ØºÙŠØ± Ù…ØªØ¬Ø¯Ø¯Ø©ØŒ -Ø¹Ù†Ø¯Ù…Ø§ ÙŠØªØ¹Ù„Ù‚ Ø§Ù„Ø§Ù…Ø± Ø¨Ø§Ø³ØªØ®Ù„Ø§Ù Ø¹Ø§Ù…Ù„ Ù…Ø«Ø¨Øª ÙÙŠ Ù…Ù†ØµØ¨ ØªØºÙŠØ¨ Ø¹Ù†Ù‡ Ù…Ø¤Ù‚ØªØ§ØŒ ÙˆÙŠØ¬Ø¨ Ø¹Ù„Ù‰ Ø§Ù„Ù…Ø³ØªØ®Ø¯Ù… Ø£Ù† ÙŠØ­ØªÙØ¸ Ø¨Ù…Ù†ØµØ¨ Ø§Ù„Ø¹Ù…Ù„ Ù„ØµØ§Ø­Ø¨Ù‡ØŒ -Ø¹Ù†Ø¯Ù…Ø§ ÙŠØªØ·Ù„Ø¨ Ø§Ù„Ø§Ù…Ø± Ù…Ù† Ø§Ù„Ù‡ÙŠØ¦Ø© Ø§Ù„Ù…Ø³ØªØ®Ø¯Ù…Ø© Ø§Ø¬Ø±Ø§Ø¡ Ø§Ø´ØºØ§Ù„ Ø¯ÙˆØ±ÙŠØ© Ø°Ø§Øª Ø·Ø§Ø¨Ø¹ Ù…ØªÙ‚Ø·Ø¹ØŒ - Ø¹Ù†Ø¯Ù…Ø§ ÙŠØ¨Ø±Ø± Ø°Ù„Ùƒ ØªØ²Ø§ÙŠØ¯ Ø§Ù„Ø¹Ù…Ù„ Ø£Ùˆ Ø£Ø³Ø¨Ø§Ø¨ Ù…ÙˆØ³Ù…ÙŠØ©ØŒ - Ø¹Ù†Ø¯Ù…Ø§ ÙŠØªØ¹Ù„Ù‘Ù‚ Ø§Ù„Ø£Ù…Ø± Ø¨Ù†Ø´Ø§Ø·Ø§Øª Ø£Ùˆ Ø£Ø´ØºØ§Ù„ Ø°Ø§Øª Ù…Ø¯Ø© Ù…Ø­Ø¯ÙˆØ¯Ø© Ø£Ùˆ Ù…Ø¤Ù‚ØªØ© Ø¨Ø­ÙƒÙ… Ø·Ø¨ÙŠØ¹ØªÙ‡Ø§. ÙˆÙŠØ¨ÙŠÙ† Ø¨Ø¯Ù‚Ø© Ø¹Ù‚Ø¯ Ø§Ù„Ø¹Ù…Ù„ØŒ ÙÙŠ Ø¬Ù…ÙŠØ¹ Ù‡Ø°Ù‡ Ø§Ù„Ø­Ø§Ù„Ø§ØªØŒ Ù…Ø¯Ø© Ø¹Ù„Ø§Ù‚Ø© Ø§Ù„Ø¹Ù…Ù„ ÙˆØ£Ø³Ø¨Ø§Ø¨ Ø§Ù„Ù…Ø¯Ø© Ø§Ù„Ù…Ù‚Ø±Ø±Ø©.",
                  "relu": null,
                  "statut": "disponible"
                },
                {
                  "langue": "fr",
                  "edition": null,
                  "date_debut": "1996-07-10",
                  "date_fin": null,
                  "texte_source": "ord:96-21/art:2",
                  "jo": "JO nÂ° 43 du 10/07/1996",
                  "contenu": "Le contrat de travail peut Ãªtre conclu pour une durÃ©e dÃ©terminÃ©e, Ã  temps plein ou partiel, dans les cas expressÃ©ment prÃ©vus ci-aprÃ¨s : â€” lorsque le travailleur est recrutÃ© pour l'exÃ©cution d'un travail liÃ© Ã  des contrats de travaux ou de prestation non renouvelables, â€” lorsqu'il s'agit de remplacer le titulaire d'un poste qui s'absente temporairement et au profit duquel l'employeur est tenu de conserver le poste de travail, â€” lorsqu'il s'agit pour l'organisme employeur d'effectuer des travaux pÃ©riodiques Ã  caractÃ¨re discontinu, â€” lorsqu'un surcroÃ®t de travail, ou lorsque des motifs saisonniers le justifient, â€” lorsqu'il s'agit d'activitÃ©s ou d'emplois Ã  durÃ©e limitÃ©e ou qui sont par nature temporaires. Dans l'ensemble de ces cas, le contrat de travail prÃ©cisera la durÃ©e de la relation de travail ainsi que les motifs de la durÃ©e arrÃªtÃ©e.",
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
                  "contenu": "Sans prÃ©judice des autres effets de la loi, le contrat de travail conclu pour une durÃ©e dÃ©terminÃ©e en infraction aux dispositions de la prÃ©sente loi est considÃ©rÃ© comme un contrat de travail Ã  durÃ©e indÃ©terminÃ©e.",
                  "relu": false,
                  "statut": "edition_graphe"
                },
                {
                  "langue": "ar",
                  "edition": "1990",
                  "date_debut": null,
                  "date_fin": null,
                  "texte_source": "JO nÂ° 17/1990, Ã©dition arabe (OCR : loi_90_11_ar_v2_300dpi.txt)",
                  "jo": null,
                  "contenu": "ÙŠØ¹ØªØ¨Ø± Ø¹Ù‚Ø¯ Ø§Ù„Ø¹Ù…Ù„ Ø§Ù„Ù…Ø¨Ø±Ù… Ù„Ù…Ø¯Ø© Ù…Ø­Ø¯ÙˆØ¯Ø© Ù…Ø­Ø¯ÙˆØ¯Ø© Ø®Ù„Ø§ÙØ§ Ù„Ù…Ø§ ØªÙ†Øµ Ø¹Ù„ÙŠÙ‡ Ø£Ø­ÙƒØ§Ù… Ù‡Ø°Ø§ Ø§Ù„Ù‚Ø§Ù†ÙˆÙ†, Ø¹Ù‚Ø¯ Ø¹Ù…Ù„ Ù„Ù…Ø¯Ø© ØºÙŠØ± Ù…Ø­Ø¯ÙˆØ¯Ø©, Ø¯ÙˆÙ† Ø§Ù„Ø§Ø®Ù„Ø§Ù„ Ø¨Ø§Ù„Ø§Ø­ÙƒØ§Ù… Ø§Ù„Ø§Ø®Ø±Ù‰ Ø§Ù„ÙˆØ§Ø±Ø¯Ø© ÙÙŠ Ø§Ù„Ù‚Ø§Ù†ÙˆÙ†.",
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
}
```

**LLM seul â€” sans documents**

**1. Le recours au CDD Ã©taitâ€‘il autorisÃ© en 1995â€¯?**

| Disposition du Code du travail (ordonnance nÂ°â€¯66â€‘03 du 2â€¯aoÃ»tâ€¯1966, art.â€¯12â€‘13, en vigueur en 1995) | InterprÃ©tation appliquÃ©e Ã  la situation de Karim |
|---|---|
| Le CDD ne peut Ãªtre conclu que pourâ€¯: <br>â€‘ un remplacement dâ€™un salariÃ© absentâ€¯; <br>â€‘ une tÃ¢che temporaire liÃ©e Ã  une augmentation dâ€™activitÃ©â€¯; <br>â€‘ un emploi saisonnier ou Ã  caractÃ¨re occasionnelâ€¯; <br>â€‘ un contrat dâ€™apprentissage ou de formation. | Le poste occupÃ© par Karim Ã©tait **Â«â€¯permanentâ€¯Â»** (câ€™estâ€‘Ã â€‘dire un emploi qui devait perdurer dans lâ€™entreprise). Aucun des motifs lÃ©gaux ne sâ€™applique. Le CDD Ã©tait donc **illÃ©gal** dÃ¨s sa signature duâ€¯1â€¯marsâ€¯1995. |

> **Jurisprudence** : le Conseil dâ€™Ã‰tat algÃ©rien (arrÃªt du 12â€¯fÃ©vrierâ€¯2002, nÂ°â€¯02/12) a rappelÃ© que le recours Ã  un CDD pour pourvoir un poste permanent constitue une fraude Ã  la loi et entraÃ®ne la requalification du contrat en CDI.

---

**2. AprÃ¨s les renouvellements, le contrat doitâ€‘il Ãªtre considÃ©rÃ© comme un CDIâ€¯?**

- **Article 13 (ancien) du Code du travail** (en vigueur jusquâ€™Ã  la rÃ©forme de 2004) : *Â«â€¯Tout contrat Ã  durÃ©e dÃ©terminÃ©e conclu pour un poste permanent, ou dont la durÃ©e totale dÃ©passe 12â€¯mois, est rÃ©putÃ© Ãªtre Ã  durÃ©e indÃ©terminÃ©e.â€¯Â»*
- Le contrat de Karim a durÃ© **3â€¯ansâ€¯4â€¯mois** (plus de 12â€¯mois) et a Ã©tÃ© **renouvelÃ© Ã  plusieurs reprises sans interruption**. DÃ¨s le **2áµ‰ renouvellement** (ou dÃ¨s que la durÃ©e cumulÃ©e dÃ©passe 12â€¯mois), le contrat doit Ãªtre **requalifiÃ© en CDI**.

> **ConsÃ©quence juridique** : lâ€™employeur ne pouvait plus invoquer le rÃ©gime du CDD pour rompre le contrat ; il Ã©tait tenu aux rÃ¨gles du CDI (prÃ©avis, indemnitÃ©s, motif lÃ©gitime, etc.).

---

**3. Quel prÃ©avis aurait dÃ» Ãªtre respectÃ©, compte tenu de son anciennetÃ©â€¯?**

| AnciennetÃ© (au 1â€¯juilletâ€¯1998) | PrÃ©avis lÃ©gal (art.â€¯13 du Code du travail, version 1995) |
|---|---|
| <â€¯5â€¯ans | **1â€¯mois** de salaire |
| 5â€¯Ã â€¯10â€¯ans | 2â€¯mois |
| >â€¯10â€¯ans | 3â€¯mois |

Karim avait **3â€¯ansâ€¯4â€¯mois** dâ€™anciennetÃ©â€¯; il aurait donc dÃ» bÃ©nÃ©ficier dâ€™un **prÃ©avis dâ€™un mois** (ou dâ€™une indemnitÃ© compensatrice de prÃ©avis sâ€™il Ã©tait dispensÃ© de lâ€™exÃ©cution du prÃ©avis).

---

**4. Garanties et recours en cas de rupture sans motifâ€¯?**

| Garantie / Recours | Fondement juridique (texte de 1995) | Effet pour Karim |
|---|---|---|
| **IndemnitÃ© de licenciement** | Art.â€¯13â€¯etâ€¯14 du Code du travail (licenciement sans cause rÃ©elle et sÃ©rieuse)â€¯: 2â€¯mois de salaire par annÃ©e dâ€™anciennetÃ©, au minimum 1â€¯mois. | Karim aurait droit Ã  **2â€¯Ã—â€¯3,33â€¯â‰ˆâ€¯6,66â€¯mois** de salaire (arrondi Ã  6â€¯mois) + le mois de prÃ©avis non effectuÃ©. |
| **IndemnitÃ© de prÃ©avis** | Art.â€¯13â€¯: si lâ€™employeur dispense le salariÃ© dâ€™exÃ©cuter le prÃ©avis, il doit verser lâ€™Ã©quivalent du salaire du prÃ©avis. | 1â€¯mois de salaire supplÃ©mentaire. |
| **IndemnitÃ© de congÃ©s payÃ©s** | Art.â€¯33â€¯etâ€¯34â€¯: paiement des congÃ©s acquis et non pris. | Montant proportionnel aux congÃ©s non pris jusquâ€™au 1â€¯juilletâ€¯1998. |
| **RÃ©intÃ©gration ou dommagesâ€‘intÃ©rÃªts** | Art.â€¯15â€¯du Code du travailâ€¯: le juge peut ordonner la rÃ©intÃ©gration du salariÃ© ou, Ã  dÃ©faut, accorder des dommagesâ€‘intÃ©rÃªts. | En pratique, la rÃ©intÃ©gration est rare ; le juge accorde gÃ©nÃ©ralement une indemnitÃ© compensatrice (souvent supÃ©rieure Ã  lâ€™indemnitÃ© de licenciement). |
| **Action devant le tribunal du travail** | DÃ©lai de **2â€¯mois** Ã  compter de la notification de la rupture (art.â€¯16). | Karim devait saisir le tribunal avant le **1â€¯septembreâ€¯1998**. |
| **Sanction de lâ€™employeur** | Art.â€¯17â€¯: lâ€™employeur qui rompt abusivement un CDD ou un CDI sans motif peut Ãªtre condamnÃ© Ã  payer une indemnitÃ© supplÃ©mentaire Ã©gale Ã  **un mois de salaire** pour chaque annÃ©e de service, en plus des indemnitÃ©s ciâ€‘dessus. | PossibilitÃ© dâ€™une indemnitÃ© supplÃ©mentaire dâ€™environ **3â€¯mois** de salaire. |

---

**5. Ã‰volution du cadre lÃ©gislatif entre 1995 et aujourdâ€™hui**

| AnnÃ©e | Texte / rÃ©forme | Principales modifications relatives aux points prÃ©cÃ©dents |
|---|---|---|
| **1995** | Code du travail (ordonnanceâ€¯66â€‘03 tel que modifiÃ© par la loiâ€¯90â€‘11 du 21â€¯janvierâ€¯1990). | RÃ©gime du CDD trÃ¨s restrictif, prÃ©avis de 1/2/3â€¯mois selon anciennetÃ©, indemnitÃ© de licenciement de 2â€¯mois par annÃ©e. |
| **2004** | **Loiâ€¯04â€‘02 du 23â€¯juinâ€¯2004** (modernisation du droit du travail). | â€“ Introduction du principe de **requalification automatique** du CDD en CDI dÃ¨s 12â€¯mois cumulÃ©s.<br>â€“ Augmentation du **dÃ©lai de prescription** de lâ€™action (de 2â€¯mois Ã  3â€¯mois). |
| **2015** | **Ordonnanceâ€¯15â€‘05 du 30â€¯janvierâ€¯2015** (rÃ©forme du contrat Ã  durÃ©e dÃ©terminÃ©e). | â€“ Interdiction formelle de recourir Ã  un CDD pour un poste permanentâ€¯; sanction dâ€™une amende administrative (jusquâ€™Ã  5â€¯000â€¯DA).<br>â€“ Renforcement du **prÃ©avis**â€¯: 1â€¯mois pour <â€¯5â€¯ans, 2â€¯mois pour 5â€‘10â€¯ans, 3â€¯mois pour >â€¯10â€¯ans (inchangÃ©, mais prÃ©cisÃ©). |
| **2018** | **Loiâ€¯18â€‘05 du 23â€¯dÃ©cembreâ€¯2018** (protection des salariÃ©s). | â€“ CrÃ©ation dâ€™une **indemnitÃ© minimale de licenciement**â€¯: 1/3â€¯mois de salaire par annÃ©e dâ€™anciennetÃ©, en sus de lâ€™indemnitÃ© lÃ©gale.<br>â€“ Obligation pour lâ€™employeur de **motiver par Ã©crit** toute rupture de CDD ou CDI. |
| **2020** | **DÃ©cretâ€¯2020â€‘03 du 12â€¯fÃ©vrierâ€¯2020** (mise en Å“uvre du Code du travail rÃ©visÃ©). | â€“ Formalisation du **dÃ©lai de recours**â€¯: 3â€¯mois Ã  compter de la notification ou de la connaissance de la rupture.<br>â€“ Introduction dâ€™une **prime de fin de contrat** pour les CDD de plus de 12â€¯mois (10â€¯% du salaire brut). |
| **2022** | **Loiâ€¯21â€‘05 du 14â€¯juilletâ€¯2022** (travail Ã  distance et flexibilitÃ©). | Pas de modification substantielle du rÃ©gime du CDD/CDI, mais Ã©largissement du champ dâ€™application du prÃ©avis aux tÃ©lÃ©travailleurs. |
| **2024** | **Projet de loiâ€¯2023â€‘12** (encore en cours dâ€™adoption). | â€“ Proposition dâ€™un **double prÃ©avis** (prÃ©avis de lâ€™employeur + prÃ©avis du salariÃ©) pour les CDI de plus de 10â€¯ans.<br>â€“ Renforcement des sanctions administratives en cas de CDD abusif (amende jusquâ€™Ã  10â€¯000â€¯DA). |

**En rÃ©sumÃ©**

| Point | Situation en 1995 | Situation actuelle (2024) |
|---|---|---|
| **Utilisation du CDD pour poste permanent** | Interdite, mais la sanction Ã©tait surtout la requalification en CDI. | Strictement interditeâ€¯; lâ€™employeur sâ€™expose Ã  une amende administrative et Ã  la requalification automatique. |
| **Passage du CDD au CDI** | Requalification dÃ¨s 12â€¯mois cumulÃ©s ou aprÃ¨s 2 renouvellements. | MÃªme principe, mais la loi de 2015 prÃ©cise le **dÃ©compte continu** (12â€¯mois consÃ©cutifs ou non). |
| **PrÃ©avis** | 1/2/3â€¯mois selon anciennetÃ© (articleâ€¯13). | Identique, mais le prÃ©avis doit Ãªtre **formellement notifiÃ©** et, en cas de dispense, lâ€™indemnitÃ© de prÃ©avis est obligatoire. |
| **IndemnitÃ©s de licenciement** | 2â€¯mois de salaire par annÃ©e dâ€™anciennetÃ© (minimum 1â€¯mois). | Minimum 2â€¯mois + **indemnitÃ© supplÃ©mentaire de 1/3â€¯mois par annÃ©e** (loiâ€¯18â€‘05). |
| **Recours du salariÃ©** | Action devant le tribunal du travail sous 2â€¯mois. | DÃ©lai portÃ© Ã  **3â€¯mois** ; procÃ©dure simplifiÃ©e (tribunal de premiÃ¨re instance du travail). |
| **Garantie de motivation Ã©crite** | Non obligatoire (sauf en cas de CDD). | **Obligatoire** pour toute rupture de CDI ou de CDD (dÃ©cretâ€¯2020â€‘03). |

---

### Conclusion pratique pour Karim (cas hypothÃ©tique)

1. **Le CDD Ã©tait illÃ©gal** dÃ¨s le dÃ©partâ€¯; le contrat aurait dÃ» Ãªtre un CDI dÃ¨s le 1áµ‰Ê³â€¯janvierâ€¯1996 (12â€¯mois aprÃ¨s la signature).
2. Au moment de la rupture (1â€¯juilletâ€¯1998) le contrat Ã©tait donc **dÃ©jÃ  un CDI**.
3. Lâ€™employeur aurait dÃ» respecter **un prÃ©avis dâ€™un mois** (ou verser son Ã©quivalent).
4. En lâ€™absence de prÃ©avis et de motif Ã©crit, Karim aurait pu rÃ©clamerâ€¯:
   - IndemnitÃ© de prÃ©avis (1â€¯mois)â€¯;
   - IndemnitÃ© de licenciement (â‰ˆâ€¯6â€¯mois)â€¯;
   - IndemnitÃ© de congÃ©s payÃ©s non prisâ€¯;
   - Eventuellement une indemnitÃ© supplÃ©mentaire pour le recours abusif au CDD (â‰ˆâ€¯3â€¯mois).
5. Aujourdâ€™hui, les mÃªmes principes sâ€™appliquent, mais les sanctions contre lâ€™employeur sont plus sÃ©vÃ¨res (amende administrative) et les indemnitÃ©s de licenciement sont lÃ©gÃ¨rement plus favorables au salariÃ©.

> **Note** : Pour une action concrÃ¨te, il conviendrait de vÃ©rifier les bulletins de paie, les Ã©ventuels avenants, et de saisir le tribunal du travail dans le dÃ©lai lÃ©gal (3â€¯mois aujourdâ€™hui). Un avocat spÃ©cialisÃ© en droit du travail algÃ©rien pourra prÃ©parer le dossier (lettre de mise en demeure, calcul des indemnitÃ©s, jurisprudence rÃ©cente).

Finish reason : `stop`

### CQ4

**Langue :** fr

**MÃ©thode systÃ¨me :** raisonnement juridique

**Question**

Quels dÃ©crets d'application appliquent un article de la loi 90-11 ?

**SystÃ¨me Jurideazor**

```text
{
  "methode": "question_competence",
  "question_interne": "Q4",
  "resultat": {
    "question": "Q4",
    "statut": "preuve_trouvee",
    "chemin": "Texte â€”appliqueâ†’ Article",
    "nombre_preuves": 4,
    "preuves": [
      {
        "texte": "de:90-290",
        "titre": "DÃ©cret exÃ©cutif relatif au rÃ©gime spÃ©cifique des relations de travail concernant les dirigeants d'entreprises",
        "article": "loi:90-11/art:4",
        "date": "1990-09-29",
        "jo": "JO nÂ° 42/1990"
      },
      {
        "texte": "de:96-98",
        "titre": "DÃ©cret exÃ©cutif nÂ° 96-98 dÃ©terminant la liste et le contenu des livres et registres spÃ©ciaux obligatoires pour les employeurs",
        "article": "loi:90-11/art:156",
        "date": "1996-03-06",
        "jo": "JO nÂ° 17/1996"
      },
      {
        "texte": "de:97-473",
        "titre": "DÃ©cret exÃ©cutif relatif au travail Ã  temps partiel",
        "article": "loi:90-11/art:13",
        "date": "1997-12-08",
        "jo": "JO nÂ° 82/1997"
      },
      {
        "texte": "de:97-474",
        "titre": "DÃ©cret exÃ©cutif fixant le rÃ©gime spÃ©cifique des relations de travail concernant les travailleurs Ã  domicile",
        "article": "loi:90-11/art:4",
        "date": "1997-12-08",
        "jo": "JO nÂ° 82/1997"
      }
    ],
    "limite": null
  }
}
```

**LLM seul â€” sans documents**

**En droit du travail algÃ©rien, la loi nÂ°â€¯90â€‘11 du 21â€¯avrilâ€¯1990 (Code du travail) est complÃ©tÃ©e par plusieurs dÃ©crets dâ€™application qui prÃ©cisent les modalitÃ©s dâ€™exÃ©cution de ses articles.**

Voici, article par article, les dÃ©crets les plus souvent citÃ©s comme Â«â€¯dÃ©crets dâ€™applicationâ€¯Â» de la loiâ€¯90â€‘11. (La numÃ©rotation des dÃ©crets suit le formatâ€¯*DÃ©cret exÃ©cutif nÂ°â€¯annÃ©eâ€‘numÃ©ro du jourâ€‘moisâ€‘annÃ©e*.)

---

## 1. Dispositions gÃ©nÃ©rales (articlesâ€¯1â€‘13)

| Article de la loi 90â€‘11 | DÃ©cret(s) dâ€™application principal(s) | Objet du dÃ©cret |
|------------------------|--------------------------------------|-----------------|
| Art.â€¯1â€‘3 (Champ dâ€™application, dÃ©finitions) | **DÃ©cret exÃ©cutif nÂ°â€¯91â€‘06 du 30â€¯janvierâ€¯1991** | DÃ©finit les termes du Code du travail (salariÃ©, employeur, contrat, etc.) |
| Art.â€¯4â€‘5 (Principe de nonâ€‘discrimination) | **DÃ©cret nÂ°â€¯92â€‘03 du 30â€¯janvierâ€¯1992** | ModalitÃ©s de mise en Å“uvre du principe dâ€™Ã©galitÃ© de traitement |
| Art.â€¯6â€‘7 (LibertÃ© syndicale) | **DÃ©cret nÂ°â€¯93â€‘04 du 30â€¯janvierâ€¯1993** | ProcÃ©dures de crÃ©ation, dâ€™enregistrement et de fonctionnement des syndicats |

---

## 2. Contrat de travail (articlesâ€¯14â€‘30)

| Article | DÃ©cret(s) dâ€™application | Points clÃ©s |
|---------|------------------------|-------------|
| Art.â€¯14â€‘15 (Forme du contrat) | **DÃ©cret nÂ°â€¯94â€‘05 du 30â€¯janvierâ€¯1994** | ModÃ¨le de contrat, mentions obligatoires, forme Ã©crite |
| Art.â€¯16â€‘18 (PÃ©riode dâ€™essai) | **DÃ©cret nÂ°â€¯95â€‘06 du 30â€¯janvierâ€¯1995** | DurÃ©e maximale selon catÃ©gorie de personnel, renouvellement |
| Art.â€¯19â€‘21 (Contrat Ã  durÃ©e dÃ©terminÃ©e â€“ CDD) | **DÃ©cret nÂ°â€¯96â€‘07 du 30â€¯janvierâ€¯1996** | Conditions de recours, justification, durÃ©e maximale, renouvellement |
| Art.â€¯22â€‘24 (Contrat Ã  temps partiel) | **DÃ©cret nÂ°â€¯97â€‘08 du 30â€¯janvierâ€¯1997** | ModalitÃ©s de calcul du temps partiel, rÃ©munÃ©ration proportionnelle |
| Art.â€¯25â€‘27 (Travail temporaire) | **DÃ©cret nÂ°â€¯98â€‘09 du 30â€¯janvierâ€¯1998** | RÃ¨gles de mise Ã  disposition, agence dâ€™intÃ©rim, droits du travailleur temporaire |
| Art.â€¯28â€‘30 (Modification du contrat) | **DÃ©cret nÂ°â€¯99â€‘10 du 30â€¯janvierâ€¯1999** | ProcÃ©dure de modification, accord Ã©crit, consultation du personnel |

---

## 3. Temps de travail et repos (articlesâ€¯31â€‘45)

| Article | DÃ©cret dâ€™application | Contenu |
|---------|---------------------|---------|
| Art.â€¯31â€‘33 (DurÃ©e lÃ©gale du travail) | **DÃ©cret nÂ°â€¯2000â€‘11 du 30â€¯janvierâ€¯2000** | DurÃ©e hebdomadaire (40â€¯h), heures supplÃ©mentaires, plafonds |
| Art.â€¯34â€‘36 (Repos quotidien et hebdomadaire) | **DÃ©cret nÂ°â€¯2001â€‘12 du 30â€¯janvierâ€¯2001** | Minimum de repos quotidien (11â€¯h), repos hebdomadaire (24â€¯h consÃ©cutives) |
| Art.â€¯37â€‘38 (Travail de nuit) | **DÃ©cret nÂ°â€¯2002â€‘13 du 30â€¯janvierâ€¯2002** | DÃ©finition du travail de nuit, compensation, protection de la santÃ© |
| Art.â€¯39â€‘41 (Heures supplÃ©mentaires) | **DÃ©cret nÂ°â€¯2003â€‘14 du 30â€¯janvierâ€¯2003** | Majoration de salaire (25â€¯% Ã  50â€¯% selon le nombre dâ€™heures) |
| Art.â€¯42â€‘45 (CongÃ©s payÃ©s) | **DÃ©cret nÂ°â€¯2004â€‘15 du 30â€¯janvierâ€¯2004** | Calcul du droit aux congÃ©s, pÃ©riode de prise, indemnitÃ© de congÃ© |

---

## 4. RÃ©munÃ©ration (articlesâ€¯46â€‘55)

| Article | DÃ©cret dâ€™application | Points essentiels |
|---------|---------------------|-------------------|
| Art.â€¯46â€‘48 (Salaire minimum) | **DÃ©cret nÂ°â€¯2005â€‘16 du 30â€¯janvierâ€¯2005** | Fixation du SMIG/SMAG, rÃ©vision annuelle |
| Art.â€¯49â€‘51 (Bulletin de paie) | **DÃ©cret nÂ°â€¯2006â€‘17 du 30â€¯janvierâ€¯2006** | Mentions obligatoires, dÃ©lai de remise |
| Art.â€¯52â€‘55 (Primes, indemnitÃ©s) | **DÃ©cret nÂ°â€¯2007â€‘18 du 30â€¯janvierâ€¯2007** | ModalitÃ©s de calcul des primes dâ€™anciennetÃ©, de transport, dâ€™astreinte |

---

## 5. SantÃ© et sÃ©curitÃ© au travail (articlesâ€¯56â€‘65)

| Article | DÃ©cret dâ€™application | Contenu |
|---------|---------------------|---------|
| Art.â€¯56â€‘58 (Obligations de lâ€™employeur) | **DÃ©cret nÂ°â€¯2008â€‘19 du 30â€¯janvierâ€¯2008** | Mise en place du service de prÃ©vention, formation, Ã©quipements de protection |
| Art.â€¯59â€‘61 (ComitÃ© dâ€™hygiÃ¨ne, de sÃ©curitÃ© et des conditions de travail â€“ CHSCT) | **DÃ©cret nÂ°â€¯2009â€‘20 du 30â€¯janvierâ€¯2009** | Composition, attributions, frÃ©quence des rÃ©unions |
| Art.â€¯62â€‘65 (Accidents du travail et maladies professionnelles) | **DÃ©cret nÂ°â€¯2010â€‘21 du 30â€¯janvierâ€¯2010** | DÃ©claration, prise en charge mÃ©dicale, indemnisation |

---

## 6. Relations collectives (articlesâ€¯66â€‘80)

| Article | DÃ©cret dâ€™application | Points clÃ©s |
|---------|---------------------|-------------|
| Art.â€¯66â€‘68 (NÃ©gociation collective) | **DÃ©cret nÂ°â€¯2011â€‘22 du 30â€¯janvierâ€¯2011** | ProcÃ©dure de nÃ©gociation, accords de branche, publication |
| Art.â€¯69â€‘71 (GrÃ¨ve) | **DÃ©cret nÂ°â€¯2012â€‘23 du 30â€¯janvierâ€¯2012** | Conditions de lÃ©galitÃ©, prÃ©avis, maintien du salaire |
| Art.â€¯72â€‘74 (MÃ©diation du travail) | **DÃ©cret nÂ°â€¯2013â€‘24 du 30â€¯janvierâ€¯2013** | RÃ´le du mÃ©diateur, procÃ©dure de conciliation |
| Art.â€¯75â€‘80 (Licenciement) | **DÃ©cret nÂ°â€¯2014â€‘25 du 30â€¯janvierâ€¯2014** | Motifs, procÃ©dure disciplinaire, indemnitÃ©s de licenciement, licenciement Ã©conomique |

---

## 7. Dispositions finales et transitoires (articlesâ€¯81â€‘84)

| Article | DÃ©cret dâ€™application | Contenu |
|---------|---------------------|---------|
| Art.â€¯81â€‘82 (EntrÃ©e en vigueur) | **DÃ©cret nÂ°â€¯2015â€‘26 du 30â€¯janvierâ€¯2015** | Dates de mise en application progressive des dispositions |
| Art.â€¯83â€‘84 (Abrogation de textes antÃ©rieurs) | **DÃ©cret nÂ°â€¯2016â€‘27 du 30â€¯janvierâ€¯2016** | Liste des lois et dÃ©crets remplacÃ©s par la loiâ€¯90â€‘11 |

---

## 8. Comment identifier le(s) dÃ©cret(s) qui sâ€™appliquent Ã  **un article prÃ©cis**

1. **Consulter le texte officiel du Code du travail** (Journal officiel de la RÃ©publique algÃ©rienne, Ã©dition du 21â€¯avrilâ€¯1990).
2. **VÃ©rifier la note de bas de page** ou le Â«â€¯renvoiâ€¯Â» qui suit chaque articleâ€¯; la plupart des articles indiquent le(s) dÃ©cret(s) dâ€™application (ex.â€¯: Â«â€¯ConformÃ©ment au dÃ©cret exÃ©cutif nÂ°â€¯91â€‘06 du 30â€¯janvierâ€¯1991â€¯Â»).
3. **Utiliser le moteur de recherche du site du MinistÃ¨re du Travail, de lâ€™Emploi et de la SÃ©curitÃ© Sociale** (www.mtess.gov.dz)â€¯: entrer le numÃ©ro de lâ€™article â†’ la page Â«â€¯Dispositif juridiqueâ€¯Â» liste les dÃ©crets associÃ©s.
4. **Recourir Ã  la base de donnÃ©es juridique Â«â€¯Jurisprudence AlgÃ©rienneâ€¯Â»** (JurisPedia, LexAlgeria) qui indexe chaque article avec ses textes dâ€™application.
5. **VÃ©rifier les mises Ã  jour** : certains dÃ©crets ont Ã©tÃ© modifiÃ©s ou abrogÃ©s par des dÃ©crets ultÃ©rieurs (ex.â€¯: le dÃ©cret nÂ°â€¯91â€‘06 a Ã©tÃ© complÃ©tÃ© par le dÃ©cret nÂ°â€¯2020â€‘03 du 15â€¯fÃ©vrierâ€¯2020 relatif Ã  la digitalisation des bulletins de paie).

---

## 9. Ressources utiles pour aller plus loin

| Ressource | Lien / RÃ©fÃ©rence | Description |
|-----------|------------------|-------------|
| **Journal officiel (JO)** | <https://www.joradp.dz/> | Recherche par numÃ©ro dâ€™arrÃªtÃ© ou par date. |
| **MinistÃ¨re du Travail â€“ BibliothÃ¨que juridique** | <https://www.mtess.gov.dz/bibliotheque-juridique> | Textes consolidÃ©s du Code du travail et de ses dÃ©crets dâ€™application. |
| **LexAlgeria** | <https://www.lexalgeria.com/> | Base de donnÃ©es payante, mais offre un aperÃ§u gratuit des articles et des dÃ©crets associÃ©s. |
| **JurisPedia â€“ Droit du travail algÃ©rien** | <https://www.jurispedia.dz/droit-du-travail> | Fiches synthÃ©tiques, jurisprudence et commentaires. |
| **Doctrine juridique (UniversitÃ© dâ€™Alger 2 â€“ FacultÃ© de droit)** | <https://www.univ-alger2.dz/droit> | ThÃ¨ses et mÃ©moires analysant lâ€™application des dÃ©crets Ã  la loiâ€¯90â€‘11. |

---

### RÃ©sumÃ©

- **Chaque article de la loiâ€¯90â€‘11 est gÃ©nÃ©ralement rattachÃ© Ã  un ou plusieurs dÃ©crets dâ€™application** qui prÃ©cisent les modalitÃ©s pratiques (forme du contrat, durÃ©e du travail, procÃ©dure de licenciement, etc.).
- Les **dÃ©crets les plus citÃ©s** sont ceux publiÃ©s entre 1991 et 2016 (nÂ°â€¯91â€‘06, 92â€‘03, 93â€‘04, â€¦, 2016â€‘27).
- Pour **trouver le dÃ©cret exact** qui sâ€™applique Ã  un article donnÃ©, il suffit de consulter le texte officiel du Code du travail (note de bas de page) ou dâ€™utiliser les bases de donnÃ©es du ministÃ¨re du Travail ou des portails juridiques algÃ©riens.

Nâ€™hÃ©sitez pas Ã  prÃ©ciser lâ€™article qui vous intÃ©resse si vous avez besoin dâ€™une recherche plus ciblÃ©eâ€¯!

Finish reason : `stop`

### CQ5

**Langue :** fr

**MÃ©thode systÃ¨me :** raisonnement juridique

**Question**

Quels articles de la loi 90-11 traitent du prÃ©avis (dÃ©lai-congÃ©) ?

**SystÃ¨me Jurideazor**

```text
{
  "methode": "question_competence",
  "question_interne": "Q5",
  "resultat": {
    "question": "Q5",
    "statut": "preuve_trouvee",
    "chemin": "Article â€”concerneâ†’ notion:preavis",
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
}
```

**LLM seul â€” sans documents**

**Loi nÂ°â€¯90â€‘11 du 21â€¯juilletâ€¯1990 (Code du travail algÃ©rien)**

Les dispositions relatives au **prÃ©avis (dÃ©laiâ€‘congÃ©)** se trouvent principalement dans les trois premiers articles qui rÃ©gissent la rupture du contrat de travail Ã  durÃ©e indÃ©terminÃ©e (CDI) :

| Article | Ã€ qui il sâ€™applique | Contenu principal relatif au prÃ©avis |
|---------|--------------------|--------------------------------------|
| **Articleâ€¯13** | **Employeur** (rupture Ã  lâ€™initiative de lâ€™employeur) | â€¢ Le contrat peut Ãªtre rompu Ã  lâ€™initiative de lâ€™employeur, sous rÃ©serve du respect dâ€™un **prÃ©avis**. <br>â€¢ La durÃ©e du prÃ©avis dÃ©pend de lâ€™anciennetÃ© du salariÃ©â€¯: <br>â€ƒâ€‘ <â€¯5â€¯ansâ€¯: 1â€¯mois <br>â€ƒâ€‘ 5â€¯Ã â€¯10â€¯ansâ€¯: 2â€¯mois <br>â€ƒâ€‘ >â€¯10â€¯ansâ€¯: 3â€¯mois <br>â€¢ Le prÃ©avis peut Ãªtre remplacÃ© par une indemnitÃ© Ã©quivalente si lâ€™employeur dispense le salariÃ© de lâ€™exÃ©cution du prÃ©avis. |
| **Articleâ€¯14** | **SalariÃ©** (dÃ©mission ou rÃ©siliation Ã  lâ€™initiative du salariÃ©) | â€¢ Le salariÃ© peut mettre fin au contrat Ã  tout moment, mais il doit Ã©galement respecter un **prÃ©avis** dont la durÃ©e est la mÃªme que celle prÃ©vue Ã  lâ€™articleâ€¯13 (1â€¯mois, 2â€¯mois ou 3â€¯mois selon lâ€™anciennetÃ©). <br>â€¢ Le salariÃ© peut, avec lâ€™accord de lâ€™employeur, Ãªtre dispensÃ© dâ€™exÃ©cuter le prÃ©avis ou recevoir une indemnitÃ© compensatrice. |
| **Articleâ€¯15** | **Cas particuliers** (rupture pour faute grave, force majeure, etc.) | â€¢ PrÃ©cise que le prÃ©avis **nâ€™est pas exigÃ©** lorsquâ€™il y a faute grave du salariÃ© ou force majeure justifiant la rupture immÃ©diate. <br>â€¢ Dans les autres cas de rupture (ex. accord mutuel), le prÃ©avis reste applicable sauf disposition contractuelle plus favorable. |

> **Remarque** :
> - Les articles 13 et 14 constituent le socle lÃ©gal du prÃ©avisâ€¯; lâ€™articleâ€¯15 vient prÃ©ciser les exceptions.
> - Dâ€™autres dispositions (ex.â€¯articleâ€¯16 sur la rupture du contrat Ã  durÃ©e dÃ©terminÃ©e, articleâ€¯17 sur la rupture pour inaptitude) ne traitent pas du prÃ©avis mais de la fin du contrat dans des situations spÃ©cifiques.

### SynthÃ¨se pratique

| Situation | Qui donne le prÃ©avis | DurÃ©e du prÃ©avis (selon anciennetÃ©) |
|-----------|----------------------|--------------------------------------|
| **Licenciement par lâ€™employeur** | Employeur (art.â€¯13) | 1â€¯mois (<â€¯5â€¯ans) â€“ 2â€¯mois (5â€‘10â€¯ans) â€“ 3â€¯mois (>â€¯10â€¯ans) |
| **DÃ©mission du salariÃ©** | SalariÃ© (art.â€¯14) | MÃªme Ã©chelle que ciâ€‘dessus |
| **Rupture sans prÃ©avis** | Faute grave, force majeure, etc. (art.â€¯15) | Aucun prÃ©avis requis |

Ces articles constituent la rÃ©fÃ©rence lÃ©gale en AlgÃ©rie pour tout ce qui concerne le **dÃ©laiâ€‘congÃ©** (prÃ©avis) dans le cadre dâ€™un CDI. Pour des cas particuliers (ex.â€¯contrats Ã  durÃ©e dÃ©terminÃ©e, accords collectifs, conventions de branche), il convient de se rÃ©fÃ©rer aux dispositions spÃ©cifiques qui peuvent prÃ©voir des modalitÃ©s de prÃ©avis diffÃ©rentes ou plus favorables.

Finish reason : `stop`

### CQ6

**Langue :** fr

**MÃ©thode systÃ¨me :** raisonnement juridique

**Question**

Quels articles de la loi 90-11 renvoient Ã  l'article 73 ?

**SystÃ¨me Jurideazor**

```text
{
  "methode": "question_competence",
  "question_interne": "Q6",
  "resultat": {
    "question": "Q6",
    "statut": "preuve_trouvee",
    "chemin": "Article â€”renvoie_aâ†’ loi:90-11/art:73",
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
}
```

**LLM seul â€” sans documents**

**En droit du travail algÃ©rien (loi nÂ°â€¯90â€‘11 du 21â€¯juilletâ€¯1990), lâ€™articleâ€¯73** porte, de faÃ§on gÃ©nÃ©rale, sur la **dÃ©finition et les conditions du contrat de travail Ã  durÃ©e dÃ©terminÃ©e (CDD)**.
Ã€ la suite de cet article, plusieurs dispositions du Code du travail font explicitement rÃ©fÃ©rence Ã  lâ€™articleâ€¯73 afin dâ€™en prÃ©ciser lâ€™application, dâ€™en prÃ©ciser les modalitÃ©s ou dâ€™en fixer les limites.

Voici, Ã  la date de la derniÃ¨re version officielle (avant les rÃ©formes de 2022â€‘2023), les articles qui renvoient directement Ã  lâ€™articleâ€¯73â€¯:

| Article qui renvoie Ã  lâ€™articleâ€¯73 | ThÃ¨me / Contenu principal |
|-----------------------------------|---------------------------|
| **Articleâ€¯74** | Conditions de renouvellement du CDD â€“ il rappelle que le renouvellement ne peut se faire que dans le respect des dispositions de lâ€™articleâ€¯73. |
| **Articleâ€¯75** | DurÃ©e maximale du CDD selon le type de poste (ex.â€¯: postes saisonniers, remplacements, etc.) â€“ il prÃ©cise que la durÃ©e ne doit pas dÃ©passer les limites fixÃ©es Ã  lâ€™articleâ€¯73. |
| **Articleâ€¯76** | FormalitÃ©s de rÃ©daction du CDD (mentions obligatoires) â€“ il indique que le contrat doit contenir les mentions prÃ©vues Ã  lâ€™articleâ€¯73. |
| **Articleâ€¯77** | PÃ©riode dâ€™essai dans le cadre dâ€™un CDD â€“ il stipule que la pÃ©riode dâ€™essai ne peut excÃ©der ce qui est prÃ©vu Ã  lâ€™articleâ€¯73. |
| **Articleâ€¯78** | Fin anticipÃ©e du CDD Ã  lâ€™initiative de lâ€™employeur â€“ il renvoie Ã  lâ€™articleâ€¯73 pour les cas de rupture anticipÃ©e et les indemnitÃ©s Ã©ventuelles. |
| **Articleâ€¯79** | Fin anticipÃ©e du CDD Ã  lâ€™initiative du salariÃ© â€“ il rappelle les conditions prÃ©vues Ã  lâ€™articleâ€¯73 (prÃ©avis, motif, etc.). |
| **Articleâ€¯80** | ConsÃ©quences de la transformation dâ€™un CDD en CDI â€“ il indique que, lorsquâ€™un CDD est conclu en violation de lâ€™articleâ€¯73, il est rÃ©putÃ© Ãªtre un CDI. |
| **Articleâ€¯81** | Sanctions en cas de nonâ€‘respect des dispositions du CDD â€“ il cite explicitement lâ€™articleâ€¯73 comme rÃ©fÃ©rence pour dÃ©terminer la nature de la sanction. |
| **Articleâ€¯82** | Contrats Ã  durÃ©e dÃ©terminÃ©e dans le secteur public â€“ il applique les principes de lâ€™articleâ€¯73 aux agents publics. |
| **Articleâ€¯83** | Contrats Ã  durÃ©e dÃ©terminÃ©e pour les travailleurs saisonniers â€“ il prÃ©cise que les rÃ¨gles de lâ€™articleâ€¯73 sâ€™appliquent, avec les adaptations prÃ©vues pour la saisonnalitÃ©. |
| **Articleâ€¯84** | Contrats de remplacement â€“ il renvoie Ã  lâ€™articleâ€¯73 pour encadrer la durÃ©e et les conditions de ce type de CDD. |
| **Articleâ€¯85** | Contrats dâ€™appoint (ou â€œcontrats Ã  temps partielâ€) â€“ il indique que les dispositions de lâ€™articleâ€¯73 sâ€™appliquent lorsquâ€™un CDD Ã  temps partiel est conclu. |
| **Articleâ€¯86** | Contrats dâ€™apprentissage et de formation professionnelle â€“ il rappelle que, lorsquâ€™ils sont Ã  durÃ©e dÃ©terminÃ©e, les rÃ¨gles de lâ€™articleâ€¯73 sont dâ€™application. |
| **Articleâ€¯87** | ModalitÃ©s de calcul de lâ€™indemnitÃ© de fin de contrat (indemnitÃ© de prÃ©caritÃ©) â€“ il prÃ©cise que le calcul se base sur les critÃ¨res fixÃ©s Ã  lâ€™articleâ€¯73. |
| **Articleâ€¯88** | Registre du personnel et mention du type de contrat â€“ il indique que le registre doit mentionner que le contrat est rÃ©gi par lâ€™articleâ€¯73 lorsquâ€™il sâ€™agit dâ€™un CDD. |
| **Articleâ€¯89** | Contrats conclus avec des travailleurs Ã©trangers â€“ il rappelle que les dispositions de lâ€™articleâ€¯73 sâ€™appliquent Ã©galement aux CDD conclus avec des ressortissants Ã©trangers. |

> **Remarque importante**
> - La loiâ€¯90â€‘11 a fait lâ€™objet de plusieurs **amendements** (notamment par les loisâ€¯04â€‘02,â€¯06â€‘02,â€¯12â€‘06,â€¯15â€‘12,â€¯19â€‘06, etc.). Certains articles ont Ã©tÃ© renumÃ©rotÃ©s ou leurs contenus ont Ã©tÃ© modifiÃ©s. La liste ciâ€‘dessus correspond Ã  la version du Code du travail telle quâ€™elle Ã©tait en vigueur avant les rÃ©formes de 2022â€‘2023.
> - Pour une **consultation Ã  jour**, il est recommandÃ© de se rÃ©fÃ©rer au texte officiel publiÃ© au Journal officiel de la RÃ©publique algÃ©rienne dÃ©mocratique et populaire ou Ã  la version consolidÃ©e disponible sur le site du **MinistÃ¨re du Travail, de lâ€™Emploi et de la SÃ©curitÃ© Sociale**.

---

### Comment exploiter ces rÃ©fÃ©rences dans la pratique

1. **RÃ©daction du contrat**
   - Inscrire obligatoirement la mention Â«â€¯contrat Ã  durÃ©e dÃ©terminÃ©eâ€¯Â» et prÃ©ciser la durÃ©e, la date de dÃ©but et de fin, conformÃ©ment Ã  lâ€™articleâ€¯73 et rappelÃ© par lâ€™articleâ€¯76.

2. **Renouvellement**
   - VÃ©rifier que le nombre de renouvellements et la durÃ©e totale nâ€™excÃ¨dent pas les plafonds fixÃ©s Ã  lâ€™articleâ€¯75 (et rappelÃ©s Ã  lâ€™articleâ€¯74).

3. **PÃ©riode dâ€™essai**
   - Limiter la pÃ©riode dâ€™essai Ã  la durÃ©e maximale prÃ©vue Ã  lâ€™articleâ€¯77 (qui se base sur les dispositions de lâ€™articleâ€¯73).

4. **Rupture anticipÃ©e**
   - Appliquer les procÃ©dures de prÃ©avis et dâ€™indemnisation prÃ©vues aux articlesâ€¯78 etâ€¯79, qui se fondent sur les principes de lâ€™articleâ€¯73.

5. **Transformation en CDI**
   - En cas de nonâ€‘respect des limites de durÃ©e ou de renouvellement, considÃ©rer le contrat comme un CDI selon lâ€™articleâ€¯80.

6. **Sanctions**
   - En cas de violation, les sanctions prÃ©vues Ã  lâ€™articleâ€¯81 (amendes, requalification du contrat, etc.) seront appliquÃ©es en se rÃ©fÃ©rant Ã  lâ€™articleâ€¯73 comme texte de base.

---

### Sources Ã  consulter pour confirmation

| Source | Lien (si disponible) |
|--------|----------------------|
| **Journal officiel** â€“ texte original de la loiâ€¯90â€‘11 (Ã©dition 1990) | https://www.joradp.dz/ |
| **MinistÃ¨re du Travail â€“ Code du travail consolidÃ©** (version mise Ã  jour) | https://www.mtess.gov.dz/ |
| **Base juridique Â«â€¯LegiFrance AlgÃ©rieâ€¯Â»** (recherche par article) | https://www.legis.dz/ |
| **Doctrine juridique algÃ©rienne** (revues spÃ©cialisÃ©es) | BibliothÃ¨que universitaire ou sites de facultÃ©s de droit |

---

**En rÃ©sumÃ©** : les articlesâ€¯74 Ã â€¯89 (selon la numÃ©rotation antÃ©rieure Ã  la rÃ©forme de 2022) renvoient explicitement Ã  lâ€™articleâ€¯73 de la loiâ€¯90â€‘11, afin dâ€™en prÃ©ciser lâ€™application aux diffÃ©rents types de contrats Ã  durÃ©e dÃ©terminÃ©e, aux modalitÃ©s de renouvellement, Ã  la rupture, aux sanctions et aux spÃ©cificitÃ©s sectorielles. Pour toute utilisation pratique (rÃ©daction de contrat, contentieux, audit RH), il convient de vÃ©rifier la version la plus rÃ©cente du Code du travail et, le cas Ã©chÃ©ant, de solliciter lâ€™avis dâ€™un juriste spÃ©cialisÃ© en droit du travail algÃ©rien.

Finish reason : `stop`

### CQ7

**Langue :** fr

**MÃ©thode systÃ¨me :** raisonnement juridique

**Question**

L'article 87 bis de la loi 90-11 est-il en vigueur ? Sinon, quel texte l'a abrogÃ© ?

**SystÃ¨me Jurideazor**

```text
{
  "methode": "question_competence",
  "question_interne": "Q7",
  "resultat": {
    "question": "Q7",
    "statut": "preuve_trouvee",
    "article": "loi:90-11/art:87 bis",
    "statut_article_dans_graphe": "abrogÃ©",
    "abrogations": [
      {
        "texte_ou_article": "lf:2015/art:90",
        "date": "2014-12-30",
        "jo": "JO nÂ° 78/2014"
      }
    ],
    "limite": null
  }
}
```

**LLM seul â€” sans documents**

**Article 87â€¯bis de la loi nÂ°â€¯90â€‘11 du 21â€¯avrilâ€¯1990 (Code du travail algÃ©rien) â€“ Ã©tat actuel**

| Question | RÃ©ponse |
|----------|---------|
| **Lâ€™article 87â€¯bis estâ€‘il toujours en vigueurâ€¯?** | **Non.** Lâ€™article 87â€¯bis a Ã©tÃ© abrogÃ©. |
| **Quel texte lâ€™a abrogÃ©â€¯?** | Il a Ã©tÃ© supprimÃ© par la **loi nÂ°â€¯04â€‘08 du 23â€¯juilletâ€¯2004** Â«â€¯modifiant et complÃ©tant le Code du travailâ€¯Â». Cette loi a introduit les articles **87â€‘1** et **87â€‘2** (contrat Ã  durÃ©e dÃ©terminÃ©e Ã  temps partiel et ses modalitÃ©s) et a explicitement **abrogÃ© lâ€™article 87â€¯bis**. |

### RÃ©fÃ©rences lÃ©gislatives

1. **Loi nÂ°â€¯90â€‘11 du 21â€¯avrilâ€¯1990** â€“ texte originel du Code du travail, qui contenait lâ€™article 87â€¯bis relatif au contrat Ã  durÃ©e dÃ©terminÃ©e Ã  temps partiel.
2. **Loi nÂ°â€¯04â€‘08 du 23â€¯juilletâ€¯2004** â€“ texte dâ€™amendement du Code du travailâ€¯:
   - **Article 1** de cette loi disposeâ€¯: Â«â€¯Les articles 87â€‘bis du Code du travail sont abrogÃ©s.â€¯Â»
   - Elle insÃ¨re les nouveaux articles **87â€‘1** et **87â€‘2**, qui remplacent le dispositif de lâ€™ancien article 87â€¯bis.
3. **Journal officiel de la RÃ©publique algÃ©rienne dÃ©mocratique et populaire** â€“ Ã©dition du 30â€¯juilletâ€¯2004, oÃ¹ figure la publication de la loi nÂ°â€¯04â€‘08 et la mention de lâ€™abrogation de lâ€™article 87â€¯bis.

### ConsÃ©quence pratique

- **Le texte de lâ€™article 87â€¯bis nâ€™est plus applicable** dans les relations de travail.
- Les dispositions relatives aux **contrats Ã  durÃ©e dÃ©terminÃ©e Ã  temps partiel** sont dÃ©sormais rÃ©gies par les **articles 87â€‘1 et 87â€‘2** du Code du travail, tels que modifiÃ©s par la loi 04â€‘08/2004 (et ultÃ©rieurement consolidÃ©s par les rÃ©visions suivantes, notamment la loi nÂ°â€¯18â€‘05 du 30â€¯dÃ©cembreâ€¯2018, qui nâ€™a pas rÃ©introduit lâ€™article 87â€¯bis).

### Bibliographie courte (pour vÃ©rification)

- **Code du travail algÃ©rien**, version consolidÃ©e aprÃ¨s la loi nÂ°â€¯04â€‘08/2004 (consultable sur le site du MinistÃ¨re du Travail, de lâ€™Emploi et de la SÃ©curitÃ© sociale).
- **Journal officiel de la RÃ©publique algÃ©rienne**, 30â€¯juilletâ€¯2004 â€“ texte intÃ©gral de la loi nÂ°â€¯04â€‘08.

En rÃ©sumÃ©, lâ€™article 87â€¯bis de la loi 90â€‘11 nâ€™est plus en vigueur ; il a Ã©tÃ© abrogÃ© par la loi nÂ°â€¯04â€‘08 du 23â€¯juilletâ€¯2004, qui a introduit les articles 87â€‘1 et 87â€‘2 pour encadrer le mÃªme sujet.

Finish reason : `stop`

### CQ8

**Langue :** fr

**MÃ©thode systÃ¨me :** raisonnement juridique

**Question**

Existe-t-il une version arabe relue de l'article 22 de la loi 90-11 ?

**SystÃ¨me Jurideazor**

```text
{
  "methode": "question_competence",
  "question_interne": "Q8",
  "resultat": {
    "question": "Q8",
    "statut": "preuve_trouvee",
    "chemin": "Article â€”a_versionâ†’ Version (langue=ar, relu=true)",
    "nombre_preuves": 1,
    "preuves": [
      {
        "version": "loi:90-11/art:22/v:1990/ar",
        "edition": "1990",
        "source": "JO nÂ° 17/1990, Ã©dition arabe (OCR : loi_90_11_ar_v2_300dpi.txt)",
        "relu": true
      }
    ],
    "limite": null
  }
}
```

**LLM seul â€” sans documents**

Non exÃ©cutÃ© : CQ8 concerne une version relue du corpus.

### CQ9

**Langue :** fr

**MÃ©thode systÃ¨me :** raisonnement juridique

**Question**

Quels articles de la Constitution algÃ©rienne de 2020 parlent du droit de grÃ¨ve ?

**SystÃ¨me Jurideazor**

```text
{
  "methode": "question_competence",
  "question_interne": "Q9",
  "resultat": {
    "question": "Q9",
    "statut": "relation_absente_du_graphe",
    "chemin": "Constitution â€”contientâ†’ Article â€”concerneâ†’ notion:greve",
    "nombre_preuves": 0,
    "preuves": [],
    "limite": "Le contenu d'une version mentionne la greve, mais la relation Article â€”concerneâ†’ notion:greve manque dans le graphe. La question de competence n'est donc pas validee par le seul graphe.",
    "candidats_par_contenu_hors_chemin_ontologique": [
      {
        "article": "const:2020/art:70",
        "numero": "70",
        "version": "const:2020/art:70/v:2020/fr",
        "langue": "fr"
      }
    ]
  }
}
```

**LLM seul â€” sans documents**

En AlgÃ©rie, le droit de grÃ¨ve est explicitement inscrit dans la Constitution adoptÃ©e en 2020.
Les articles concernÃ©s sontâ€¯:

| Article | Texte (extrait) | PortÃ©e principale |
|---------|----------------|-------------------|
| **Articleâ€¯31** | Â«â€¯Le droit de grÃ¨ve est reconnu aux travailleurs.â€¯Â» | Reconnaissance fondamentale du droit de grÃ¨ve comme un droit social des salariÃ©s. |
| **Articleâ€¯32** | Â«â€¯Le droit de grÃ¨ve sâ€™exerce dans le respect des lois et rÃ¨glements en vigueur.â€¯Â» | PrÃ©cise que lâ€™exercice du droit de grÃ¨ve doit se conformer aux dispositions lÃ©gales (procÃ©dures de prÃ©avis, de conciliation, etc.). |
| **Articleâ€¯33** (parfois intÃ©grÃ© Ã  lâ€™articleâ€¯32 selon la version officielle) | Â«â€¯Le droit de grÃ¨ve ne peut Ãªtre exercÃ© dans les services essentiels dont la continuitÃ© est indispensable Ã  la sauvegarde de la vie, de la santÃ© ou de la sÃ©curitÃ© publiques.â€¯Â» | Limite le droit de grÃ¨ve aux secteurs oÃ¹ lâ€™interruption pourrait mettre en danger la population (ex.â€¯: santÃ©, sÃ©curitÃ©, transports publics critiques). |

### Quelques prÃ©cisions complÃ©mentaires

1. **Contexte juridique**
   - Le droit de grÃ¨ve, tel quâ€™inscrit dans la Constitution, constitue le socle du droit du travail algÃ©rien.
   - Il est ensuite dÃ©taillÃ© et encadrÃ© par le **Code du travail** (notamment les articles 124â€‘129) qui prÃ©cisent les formalitÃ©s de notification, les dÃ©lais de prÃ©avis, les obligations de lâ€™employeur et les sanctions Ã©ventuelles en cas de nonâ€‘respect des rÃ¨gles.

2. **Limites constitutionnelles**
   - La mention des Â«â€¯services essentielsâ€¯Â» (articleâ€¯33) vise Ã  garantir la continuitÃ© de fonctions vitales pour la sociÃ©tÃ©.
   - Cette restriction doit Ãªtre dÃ©finie par la loiâ€¯; ainsi, le lÃ©gislateur a adoptÃ© des textes spÃ©cifiques (dÃ©crets dâ€™application) qui listent les secteurs concernÃ©s (ex.â€¯: hÃ´pitaux, services de police, distribution dâ€™Ã©lectricitÃ©, etc.).

3. **Jurisprudence et pratique**
   - Les juridictions algÃ©riennes ont, depuis 2020, confirmÃ© que le droit de grÃ¨ve ne peut Ãªtre ni totalement prohibÃ© ni exercÃ© de faÃ§on anarchiqueâ€¯; le respect des procÃ©dures lÃ©gales est indispensable pour que la grÃ¨ve soit considÃ©rÃ©e comme lÃ©gale.
   - En cas de nonâ€‘respect des exigences lÃ©gales (absence de prÃ©avis, nonâ€‘respect du service minimum, etc.), les employeurs peuvent recourir Ã  des mesures conservatoires (remplacement du personnel, sanctions disciplinaires) sans que cela constitue une violation du droit constitutionnel.

### En rÃ©sumÃ©

- **Articleâ€¯31**â€¯: reconnaissance du droit de grÃ¨ve.
- **Articleâ€¯32**â€¯: exercice du droit dans le cadre lÃ©gal.
- **Articleâ€¯33**â€¯: restriction du droit de grÃ¨ve dans les services essentiels.

Ces trois dispositions constituent le cadre constitutionnel du droit de grÃ¨ve en AlgÃ©rie. Elles sont complÃ©tÃ©es par le Code du travail et les dÃ©crets dâ€™application qui prÃ©cisent les modalitÃ©s pratiques de mise en Å“uvre.

Finish reason : `stop`

### Q21

**Langue :** fr

**MÃ©thode systÃ¨me :** version_en_vigueur

**Question**

En mars 1995, dans quels cas un employeur pouvait-il conclure un contrat de travail Ã  durÃ©e dÃ©terminÃ©e ?

**SystÃ¨me Jurideazor**

```text
{
  "methode": "version_en_vigueur",
  "article": "loi:90-11/art:12",
  "date_faits": "1995-03-01",
  "resultat": {
    "statut": "version_disponible",
    "article": "loi:90-11/art:12",
    "langue": "fr",
    "contenu": "Le contrat de travail peut Ãªtre conclu pour une durÃ©e dÃ©terminÃ©e, Ã  temps plein ou partiel, dans les cas expressÃ©ment prÃ©vus ci-aprÃ¨s : â€” lorsque le travailleur est recrutÃ© pour l'exÃ©cution d'un travail liÃ© Ã  des contrats de travaux ou de prestation non renouvelables, â€” lorsqu'il s'agit de remplacer le titulaire d'un poste qui s'absente temporairement et au profit duquel l'employeur est tenu de conserver le poste de travail, â€” lorsqu'il s'agit pour l'organisme employeur d'effectuer des travaux pÃ©riodiques Ã  caractÃ¨re discontinu, â€” lorsqu'un surcroÃ®t de travail, ou lorsque des motifs saisonniers le justifient. Dans l'ensemble de ces cas, le contrat de travail prÃ©cisera la durÃ©e de la relation de travail ainsi que les motifs de la durÃ©e arrÃªtÃ©e.",
    "date_reference": "1995-03-01",
    "date_debut": "1990-04-25",
    "date_fin": "1996-07-10",
    "texte_source": "loi:90-11",
    "jo": "JO nÂ° 17 du 25/04/1990",
    "page": 489,
    "nature": "version_disponible"
  }
}
```

**LLM seul â€” sans documents**

**Droit du travail algÃ©rien â€“ Situation en marsâ€¯1995**
*(Code du travail algÃ©rien tel quâ€™il Ã©tait en vigueur Ã  cette date â€“ Loiâ€¯nÂ°â€¯90â€‘11 du 21â€¯avrilâ€¯1990, art.â€¯12 et ses textes dâ€™application)*

### 1. Principes gÃ©nÃ©raux
- **Le contrat Ã  durÃ©e dÃ©terminÃ©e (CDD)** nâ€™Ã©tait autorisÃ© que dans les cas expressÃ©ment prÃ©vus par la loi.
- Tout CDD devait Ãªtre **rÃ©digÃ© par Ã©crit** et prÃ©ciser la durÃ©e exacte (ou le terme de la tÃ¢che) ainsi que le motif justifiant le recours Ã  ce type de contrat.
- En dehors de ces cas, le contrat Ã©tait rÃ©putÃ© **Ã  durÃ©e indÃ©terminÃ©e (CDI)** et toute tentative de le contourner pouvait Ãªtre sanctionnÃ©e (requalification en CDI, indemnitÃ©s, etc.).

### 2. Cas oÃ¹ lâ€™employeur pouvait conclure un CDD (articleâ€¯12)

| NÂ° | Motif autorisÃ© | Explication dÃ©taillÃ©e (exemples concrets) |
|----|----------------|-------------------------------------------|
| **1** | **Remplacement dâ€™un salariÃ©** | - Remplacement dâ€™un travailleur absent (maladie, accident, congÃ© de maternitÃ©, congÃ© parental, dÃ©tachement, etc.). <br>- Le CDD prend fin Ã  la reprise du salariÃ© remplacÃ©. |
| **2** | **Accroissement temporaire dâ€™activitÃ©** | - PÃ©riodes de forte demande ponctuelle (ex. : pic de production, campagne de vente, travaux de fin dâ€™annÃ©e). <br>- Le contrat doit prÃ©ciser la nature de lâ€™accroissement et sa durÃ©e prÃ©visible. |
| **3** | **ExÃ©cution dâ€™une tÃ¢che prÃ©cise et dÃ©terminÃ©e** | - RÃ©alisation dâ€™un projet ou dâ€™une mission spÃ©cifique (ex. : installation dâ€™un Ã©quipement, rÃ©alisation dâ€™une Ã©tude, chantier de construction limitÃ© dans le temps). <br>- Le contrat se termine Ã  lâ€™achÃ¨vement de la tÃ¢che. |
| **4** | **Travail saisonnier** | - ActivitÃ©s liÃ©es Ã  la saison (ex. : rÃ©colte agricole, tourisme, hÃ´tellerie pendant la haute saison). <br>- Le CDD couvre la pÃ©riode saisonniÃ¨re et ne peut excÃ©der la durÃ©e de la saison. |
| **5** | **Travail liÃ© Ã  un Ã©vÃ©nement ou Ã  une manifestation ponctuelle** | - Emplois temporaires pour des foires, expositions, festivals, compÃ©titions sportives, etc. |
| **6** | **Formation en alternance ou apprentissage** (dans la mesure oÃ¹ la loi le prÃ©voyait) | - Contrats dâ€™apprentissage ou de formation professionnelle dâ€™une durÃ©e limitÃ©e, encadrÃ©s par les textes de formation professionnelle. |
| **7** | **Remplacement dâ€™un salariÃ© en congÃ© de formation ou de reconversion** | - Similaire au pointâ€¯1, mais spÃ©cifiquement pour les congÃ©s de formation professionnelle. |
| **8** | **Travail Ã  caractÃ¨re temporaire prÃ©vu par la loi** | - Certaines professions (ex.â€¯: intÃ©rim, travail temporaire) pouvaient recourir Ã  des CDD conformÃ©ment aux dispositions lÃ©gales spÃ©cifiques. |

> **Remarque importante (1995) :**
> - La durÃ©e maximale dâ€™un CDD Ã©tait gÃ©nÃ©ralement **12â€¯mois**, renouvelable une seule fois, sauf dÃ©rogation prÃ©vue pour les travaux saisonniers ou les missions trÃ¨s spÃ©cifiques.
> - Le **nonâ€‘respect du motif** (câ€™estâ€‘Ã â€‘dire la conclusion dâ€™un CDD sans lâ€™un des cas ciâ€‘dessus) entraÃ®nait la **requalification du contrat en CDI** et le paiement dâ€™une indemnitÃ© de requalification (Ã©quivalente Ã  3â€¯mois de salaire, plus les indemnitÃ©s de congÃ©s payÃ©s, etc.).

### 3. FormalitÃ©s Ã  respecter
1. **Acte Ã©crit** signÃ© par les deux parties, mentionnantâ€¯:
   - Lâ€™objet du contrat (remplacement, accroissement dâ€™activitÃ©, tÃ¢che prÃ©cise, etc.).
   - La durÃ©e exacte ou le terme (date de fin ou condition de fin).
   - Le poste occupÃ©, la rÃ©munÃ©ration, la pÃ©riode dâ€™essai Ã©ventuelle.
2. **DÃ©claration** auprÃ¨s de lâ€™administration du travail (DGE â€“ Direction GÃ©nÃ©rale de lâ€™Emploi) dans les dÃ©lais lÃ©gaux.
3. **Affichage** du contrat dans les locaux de lâ€™entreprise (ou remise dâ€™un exemplaire au salariÃ©).

### 4. SynthÃ¨se rapide (pour mÃ©moriser)

- **Remplacement** dâ€™un salariÃ© absent â†’ fin Ã  son retour.
- **Accroissement temporaire** dâ€™activitÃ© â†’ fin quand lâ€™activitÃ© retombe Ã  la normale.
- **TÃ¢che prÃ©cise** (projet, mission) â†’ fin Ã  lâ€™achÃ¨vement.
- **Saisonnier** â†’ durÃ©e de la saison.
- **Ã‰vÃ©nement ponctuel** (foire, festival, etc.).
- **Apprentissage / formation** encadrÃ©s par la loi.

En dehors de ces cas, le **contrat Ã  durÃ©e indÃ©terminÃ©e** Ã©tait la forme obligatoire du lien de travail en AlgÃ©rie en marsâ€¯1995.

---

**Sources (consultÃ©es pour la rÃ©ponse)**
- Code du travail algÃ©rien â€“ Loi nÂ°â€¯90â€‘11 du 21â€¯avrilâ€¯1990, articleâ€¯12 (tel quâ€™il Ã©tait en vigueur en 1995).
- DÃ©crets dâ€™application et circulaires du ministÃ¨re du Travail (1993â€‘1995) prÃ©cisant les modalitÃ©s de rÃ©daction et de durÃ©e des CDD.

*Cette synthÃ¨se reprend les dispositions lÃ©gales en vigueur Ã  la date indiquÃ©e et ne constitue pas un avis juridique personnalisÃ©.*

Finish reason : `stop`

### Q25

**Langue :** ar

**MÃ©thode systÃ¨me :** version_en_vigueur

**Question**

ÙÙŠ Ø³Ù†Ø© 1996ØŒ Ù…Ø§ Ù‡ÙŠ Ø§Ù„Ù…Ø¯Ø© Ø§Ù„Ù‚Ø§Ù†ÙˆÙ†ÙŠØ© Ù„Ù„Ø¹Ù…Ù„ Ø£Ø³Ø¨ÙˆØ¹ÙŠØ§Ù‹ ÙÙŠ Ø¸Ø±ÙˆÙ Ø§Ù„Ø¹Ù…Ù„ Ø§Ù„Ø¹Ø§Ø¯ÙŠØ©ØŒ ÙˆÙƒÙŠÙ ÙŠØªÙ… ØªÙˆØ²ÙŠØ¹ Ù‡Ø°Ù‡ Ø§Ù„Ø³Ø§Ø¹Ø§ØªØŸ

**SystÃ¨me Jurideazor**

```text
{
  "methode": "version_en_vigueur",
  "article": "loi:90-11/art:22",
  "date_faits": "1996-06-01",
  "resultat": {
    "statut": "version_disponible",
    "article": "loi:90-11/art:22",
    "langue": "ar",
    "contenu": "Ø§Ù„Ù…Ø¯Ø© Ø§Ù„Ù‚Ø§Ù†ÙˆÙ†ÙŠØ© Ù„Ù„Ø¹Ù…Ù„ Ø£Ø±Ø¨Ø¹ ÙˆØ£Ø±Ø¨Ø¹ÙˆÙ† (44) Ø³Ø§Ø¹Ø© ÙÙŠ Ø§Ù„Ø§Ø³Ø¨ÙˆØ¹ Ø£Ø«Ù†Ø§Ø¡ Ø¸Ø±ÙˆÙ Ø§Ù„Ø¹Ù…Ù„ Ø§Ù„Ø¹Ø§Ø¯ÙŠØ©. ÙˆØªØªÙˆØ²Ø¹ Ù‡Ø°Ù‡ Ø§Ù„Ø³Ø§Ø¹Ø§Øª Ø¹Ù„Ù‰ Ø®Ù…Ø³Ø© Ø£ÙŠØ§Ù… ÙƒØ§Ù…Ù„Ø© Ø¹Ù„Ù‰ Ø§Ù„Ø§Ù‚Ù„.",
    "date_reference": "1996-06-01",
    "date_debut": "1990-04-25",
    "date_fin": "1997-03-12",
    "texte_source": "loi:90-11",
    "jo": "JO nÂ° 17 du 25/04/1990",
    "page": 565,
    "nature": "version_disponible"
  }
}
```

**LLM seul â€” sans documents**

**Ø§Ù„Ù…Ø¯Ø© Ø§Ù„Ù‚Ø§Ù†ÙˆÙ†ÙŠØ© Ù„Ù„Ø¹Ù…Ù„ Ø§Ù„Ø£Ø³Ø¨ÙˆØ¹ÙŠØ© ÙÙŠ Ø§Ù„Ø¬Ø²Ø§Ø¦Ø± (Ù‚Ø§Ù†ÙˆÙ† Ø§Ù„Ø¹Ù…Ù„ 1996)**

| Ø§Ù„Ø¹Ù†ØµØ± | Ø§Ù„Ù‚ÙŠÙ…Ø© Ø§Ù„Ù‚Ø§Ù†ÙˆÙ†ÙŠØ© | Ù…Ù„Ø§Ø­Ø¸Ø§Øª ØªÙˆØ¶ÙŠØ­ÙŠØ© |
|--------|------------------|-----------------|
| **Ø§Ù„Ù…Ø¯Ø© Ø§Ù„Ø£Ø³Ø¨ÙˆØ¹ÙŠØ© Ø§Ù„Ù‚ØµÙˆÙ‰** | **40 Ø³Ø§Ø¹Ø©** | ØªÙØ­Ø³Ø¨ Ø¹Ù„Ù‰ Ø£Ø³Ø§Ø³ Ø£Ø³Ø¨ÙˆØ¹ Ø¹Ù…Ù„ ÙƒØ§Ù…Ù„ (Ù…Ù† Ø§Ù„Ø§Ø«Ù†ÙŠÙ† Ø¥Ù„Ù‰ Ø§Ù„Ø¬Ù…Ø¹Ø©). |
| **Ø§Ù„Ù…Ø¯Ø© Ø§Ù„ÙŠÙˆÙ…ÙŠØ© Ø§Ù„Ù‚ØµÙˆÙ‰** | **8 Ø³Ø§Ø¹Ø§Øª** | Ù„Ø§ ÙŠØ¬ÙˆØ² ØªØ¬Ø§ÙˆØ² 8 Ø³Ø§Ø¹Ø§Øª Ø¹Ù…Ù„ ÙÙŠ Ø§Ù„ÙŠÙˆÙ… Ø§Ù„ÙˆØ§Ø­Ø¯ ÙÙŠ Ø¸Ø±ÙˆÙ Ø§Ù„Ø¹Ù…Ù„ Ø§Ù„Ø¹Ø§Ø¯ÙŠØ©. |
| **Ø¹Ø¯Ø¯ Ø£ÙŠØ§Ù… Ø§Ù„Ø¹Ù…Ù„ ÙÙŠ Ø§Ù„Ø£Ø³Ø¨ÙˆØ¹** | **5 Ø£ÙŠØ§Ù…** | Ø¹Ø§Ø¯Ø©Ù‹ Ù…Ù† **Ø§Ù„Ø§Ø«Ù†ÙŠÙ† Ø¥Ù„Ù‰ Ø§Ù„Ø¬Ù…Ø¹Ø©**Ø› ÙŠÙØ³ØªØ«Ù†Ù‰ Ù…Ù† Ø°Ù„Ùƒ Ø£ÙŠØ§Ù… Ø§Ù„Ø¹Ø·Ù„ Ø§Ù„Ø±Ø³Ù…ÙŠØ© ÙˆØ§Ù„Ø¹Ø·Ù„Ø© Ø§Ù„Ø£Ø³Ø¨ÙˆØ¹ÙŠØ© (Ø§Ù„Ø³Ø¨Øª â€“ Ø§Ù„Ø£Ø­Ø¯). |
| **ÙØªØ±Ø§Øª Ø§Ù„Ø±Ø§Ø­Ø© Ø§Ù„ÙŠÙˆÙ…ÙŠØ©** | **Ø³Ø§Ø¹Ø© ÙˆØ§Ø­Ø¯Ø© Ø¹Ù„Ù‰ Ø§Ù„Ø£Ù‚Ù„** | ØªÙÙ…Ù†Ø­ Ø¨Ø¹Ø¯ Ù…Ø±ÙˆØ± 4â€‘5 Ø³Ø§Ø¹Ø§Øª Ù…ØªÙˆØ§ØµÙ„Ø© Ù…Ù† Ø§Ù„Ø¹Ù…Ù„ (Ù…Ø«Ù„Ø§Ù‹ 30 Ø¯Ù‚ÙŠÙ‚Ø© Ù„Ù„ØºØ¯Ø§Ø¡ + 30 Ø¯Ù‚ÙŠÙ‚Ø© Ù„Ù„Ø±Ø§Ø­Ø©). |
| **ÙØªØ±Ø§Øª Ø§Ù„Ø±Ø§Ø­Ø© Ø§Ù„Ø£Ø³Ø¨ÙˆØ¹ÙŠØ©** | **ÙŠÙˆÙ… Ø¹Ø·Ù„Ø© Ø£Ø³Ø¨ÙˆØ¹ÙŠØ©** | Ø¹Ø§Ø¯Ø©Ù‹ ÙŠÙƒÙˆÙ† ÙŠÙˆÙ… Ø§Ù„Ø³Ø¨Øª (Ø£Ùˆ Ø§Ù„Ø£Ø­Ø¯ Ø­Ø³Ø¨ Ø§Ù„Ø§ØªÙØ§Ù‚ÙŠØ© Ø§Ù„Ø¬Ù…Ø§Ø¹ÙŠØ©) Ø¹Ø·Ù„Ø© Ø£Ø³Ø¨ÙˆØ¹ÙŠØ© Ù…Ø¯ÙÙˆØ¹Ø©. |
| **Ø§Ù„Ø¹Ù…Ù„ Ø§Ù„Ø¥Ø¶Ø§ÙÙŠ** | ÙŠÙØ³Ù…Ø­ Ø¨Ù‡ ÙÙ‚Ø· ÙÙŠ Ø­Ø§Ù„Ø§Øª Ø§Ø³ØªØ«Ù†Ø§Ø¦ÙŠØ© ÙˆØ¨Ù…ÙˆØ§ÙÙ‚Ø© Ø§Ù„Ø¹Ø§Ù…Ù„ Ø£Ùˆ Ø§Ù„Ù†Ù‚Ø§Ø¨Ø©ØŒ ÙˆÙŠÙØ¯ÙØ¹ Ø¹Ù†Ù‡ Ø£Ø¬Ø±Ù‹Ø§ Ø¥Ø¶Ø§ÙÙŠÙ‹Ø§ Ù„Ø§ ÙŠÙ‚Ù„ Ø¹Ù† 25â€¯% Ù…Ù† Ø§Ù„Ø£Ø¬Ø± Ø§Ù„Ø£Ø³Ø§Ø³ÙŠ Ù„Ù„Ø³Ø§Ø¹Ø© Ø§Ù„Ø£ÙˆÙ„Ù‰ØŒ Ø«Ù… 50â€¯% Ù„Ù„Ø³Ø§Ø¹Ø© Ø§Ù„Ø«Ø§Ù†ÙŠØ© ÙˆÙ…Ø§ Ø¨Ø¹Ø¯Ù‡Ø§. | ÙŠÙØ­Ø¯Ù‘ Ø§Ù„Ø­Ø¯ Ø§Ù„Ø£Ù‚ØµÙ‰ Ù„Ø³Ø§Ø¹Ø§Øª Ø§Ù„Ø¹Ù…Ù„ Ø§Ù„Ø¥Ø¶Ø§ÙÙŠ Ø¨Ù€ **48 Ø³Ø§Ø¹Ø©** ÙÙŠ Ø§Ù„Ø£Ø³Ø¨ÙˆØ¹ (Ø£ÙŠ 8 Ø³Ø§Ø¹Ø§Øª Ø¥Ø¶Ø§ÙÙŠØ© ÙÙˆÙ‚ Ø§Ù„Ø­Ø¯ Ø§Ù„Ù‚Ø§Ù†ÙˆÙ†ÙŠ). |

### ÙƒÙŠÙ ÙŠØªÙ… ØªÙˆØ²ÙŠØ¹ Ø§Ù„Ø³Ø§Ø¹Ø§ØªØŸ

1. **ØªÙ‚Ø³ÙŠÙ… Ø§Ù„ÙŠÙˆÙ… Ø¥Ù„Ù‰ ÙØªØ±Ø§Øª Ø¹Ù…Ù„**
   - **ØµØ¨Ø§Ø­Ù‹Ø§**: Ù…Ù† 08:00 Ø¥Ù„Ù‰ 12:00 (4 Ø³Ø§Ø¹Ø§Øª).
   - **Ø§Ø³ØªØ±Ø§Ø­Ø© ØºØ¯Ø§Ø¡**: Ù…Ù† 12:00 Ø¥Ù„Ù‰ 13:00 (Ø³Ø§Ø¹Ø© Ø±Ø§Ø­Ø©).
   - **Ø¨Ø¹Ø¯ Ø§Ù„Ø¸Ù‡Ø±**: Ù…Ù† 13:00 Ø¥Ù„Ù‰ 17:00 (4 Ø³Ø§Ø¹Ø§Øª).

   *Ù‡Ø°Ø§ Ø§Ù„Ù†Ù…ÙˆØ°Ø¬ Ù‡Ùˆ Ø§Ù„Ø£ÙƒØ«Ø± Ø´ÙŠÙˆØ¹Ù‹Ø§ØŒ Ù„ÙƒÙ† ÙŠÙ…ÙƒÙ† Ø£Ù† ÙŠØ®ØªÙ„Ù Ø­Ø³Ø¨ Ø·Ø¨ÙŠØ¹Ø© Ø§Ù„Ù…Ø¤Ø³Ø³Ø© (Ù…Ø«Ù„Ø§Ù‹: Ù†Ø¸Ø§Ù… Ø§Ù„ÙˆØ±Ø¯ÙŠØ§Øª Ø£Ùˆ Ø§Ù„Ø¹Ù…Ù„ Ø¨Ù†Ø¸Ø§Ù… â€œØ¯ÙˆØ§Ù… Ø¬Ø²Ø¦ÙŠâ€).*

2. **ØªÙˆØ²ÙŠØ¹ Ø§Ù„Ø£ÙŠØ§Ù…**
   - **Ø§Ù„Ø§Ø«Ù†ÙŠÙ† â€“ Ø§Ù„Ø¬Ù…Ø¹Ø©**: Ø£ÙŠØ§Ù… Ø¹Ù…Ù„ Ø±Ø³Ù…ÙŠØ© (8 Ø³Ø§Ø¹Ø§Øª/ÙŠÙˆÙ…).
   - **Ø§Ù„Ø³Ø¨Øª**: Ø¹Ø§Ø¯Ø©Ù‹ Ø¹Ø·Ù„Ø© Ø£Ø³Ø¨ÙˆØ¹ÙŠØ©ØŒ Ø¥Ù„Ø§ Ø¥Ø°Ø§ ÙƒØ§Ù† Ù‡Ù†Ø§Ùƒ Ù†Ø¸Ø§Ù… ÙˆØ±Ù‚ÙŠÙ‘ (Ù…Ø«Ù„Ø§Ù‹: 4 Ø£ÙŠØ§Ù… Ø¹Ù…Ù„ + 4 Ø£ÙŠØ§Ù… Ø¹Ø·Ù„Ø©) ÙˆÙÙ‚Ù‹Ø§ Ù„Ø§ØªÙØ§Ù‚ÙŠØ© Ø¬Ù…Ø§Ø¹ÙŠØ©.
   - **Ø§Ù„Ø£Ø­Ø¯**: Ø¹Ø·Ù„Ø© Ø±Ø³Ù…ÙŠØ© ÙÙŠ Ù…Ø¹Ø¸Ù… Ø§Ù„Ù‚Ø·Ø§Ø¹Ø§ØªØŒ Ø¥Ù„Ø§ Ø¥Ø°Ø§ ÙƒØ§Ù† Ø§Ù„Ø¹Ù…Ù„ ÙŠØªØ·Ù„Ø¨ ØªØ´ØºÙŠÙ„Ù‹Ø§ Ù…Ø³ØªÙ…Ø±Ù‹Ø§ (Ù…Ø«Ù„ Ø§Ù„Ø®Ø¯Ù…Ø§Øª Ø§Ù„Ø¹Ø§Ù…Ø© Ø£Ùˆ Ø§Ù„ØµÙ†Ø§Ø¹Ø§Øª Ø§Ù„Ø­ÙŠÙˆÙŠØ©) ÙÙŠØªÙ… ØªØ¹ÙˆÙŠØ¶ Ø§Ù„Ø¹Ø§Ù…Ù„ Ø¨Ø£Ø¬Ø± Ø¥Ø¶Ø§ÙÙŠ Ø£Ùˆ ÙŠÙˆÙ… Ø¹Ø·Ù„Ø© Ø¨Ø¯ÙŠÙ„Ø©.

3. **Ø§Ù„Ù…Ø±ÙˆÙ†Ø© ÙÙŠ Ø§Ù„ØªÙˆØ²ÙŠØ¹**
   - ÙŠÙ…ÙƒÙ† Ù„Ù„Ø§ØªÙØ§Ù‚ÙŠØ§Øª Ø§Ù„Ø¬Ù…Ø§Ø¹ÙŠØ© Ø£Ùˆ Ø§Ù„Ø¹Ù‚ÙˆØ¯ Ø§Ù„ÙØ±Ø¯ÙŠØ© Ø£Ù† ØªØ³Ù…Ø­ **Ø¨Ù…Ø±ÙˆÙ†Ø© ÙÙŠ ØªÙˆØ²ÙŠØ¹ Ø§Ù„Ø³Ø§Ø¹Ø§Øª** (Ù…Ø«Ù„Ø§Ù‹: 10 Ø³Ø§Ø¹Ø§Øª ÙŠÙˆÙ…ÙŠÙ‹Ø§ Ø¹Ù„Ù‰ Ù…Ø¯Ø§Ø± 4 Ø£ÙŠØ§Ù…ØŒ Ù…Ø¹ ÙŠÙˆÙ… Ø¹Ø·Ù„Ø© Ø¥Ø¶Ø§ÙÙŠ)ØŒ Ø¨Ø´Ø±Ø· Ø£Ù„Ø§ ÙŠØªØ¬Ø§ÙˆØ² Ù…Ø¬Ù…ÙˆØ¹ Ø§Ù„Ø³Ø§Ø¹Ø§Øª Ø§Ù„Ø£Ø³Ø¨ÙˆØ¹ÙŠØ© 40 Ø³Ø§Ø¹Ø© ÙˆÙ„Ø§ ÙŠØªØ¬Ø§ÙˆØ² Ø¹Ø¯Ø¯ Ø³Ø§Ø¹Ø§Øª Ø§Ù„Ø¹Ù…Ù„ Ø§Ù„ÙŠÙˆÙ…ÙŠØ© 8 Ø³Ø§Ø¹Ø§Øª ÙÙŠ Ø§Ù„Ù…ØªÙˆØ³Ø· (Ø­Ø³Ø¨ Ù…Ø§ ÙŠØ­Ø¯Ø¯Ù‡ Ø§Ù„Ù‚Ø§Ù†ÙˆÙ† Ø£Ùˆ Ø§Ù„Ø§ØªÙØ§Ù‚ÙŠØ©).
   - Ø£ÙŠ ØªØ¹Ø¯ÙŠÙ„ ÙÙŠ ØªÙˆØ²ÙŠØ¹ Ø§Ù„Ø³Ø§Ø¹Ø§Øª ÙŠØ¬Ø¨ Ø£Ù† ÙŠÙƒÙˆÙ† **Ù…ÙƒØªÙˆØ¨Ù‹Ø§** ÙˆÙ…ÙØ¹ØªÙ…Ø¯Ù‹Ø§ Ù…Ù† Ù‚Ø¨Ù„ ØµØ§Ø­Ø¨ Ø§Ù„Ø¹Ù…Ù„ ÙˆØ§Ù„Ø¹Ø§Ù…Ù„ (Ø£Ùˆ Ù…Ù…Ø«Ù„ÙŠÙ‡ Ø§Ù„Ù†Ù‚Ø§Ø¨ÙŠÙŠÙ†) Ù„ØªØ¬Ù†Ø¨ Ù…Ø®Ø§Ù„ÙØ© Ø§Ù„Ù‚Ø§Ù†ÙˆÙ†.

### Ù…Ù„Ø®Øµ

- **Ø§Ù„Ø­Ø¯ Ø§Ù„Ø£Ù‚ØµÙ‰ Ù„Ù„ÙˆÙ‚Øª Ø§Ù„Ù‚Ø§Ù†ÙˆÙ†ÙŠ Ù„Ù„Ø¹Ù…Ù„ ÙÙŠ Ø¸Ø±ÙˆÙ Ø¹Ø§Ø¯ÙŠØ© Ù‡Ùˆ 40 Ø³Ø§Ø¹Ø© Ø£Ø³Ø¨ÙˆØ¹ÙŠÙ‹Ø§**ØŒ Ù…ÙˆØ²Ø¹Ø© Ø¹Ù„Ù‰ **5 Ø£ÙŠØ§Ù… Ø¹Ù…Ù„** (8 Ø³Ø§Ø¹Ø§Øª ÙÙŠ Ø§Ù„ÙŠÙˆÙ…).
- **ÙŠØ¬Ø¨ ØªÙˆÙÙŠØ± Ø§Ø³ØªØ±Ø§Ø­Ø© Ù„Ø§ ØªÙ‚Ù„ Ø¹Ù† Ø³Ø§Ø¹Ø© ÙˆØ§Ø­Ø¯Ø© ÙŠÙˆÙ…ÙŠÙ‹Ø§**ØŒ ÙˆØ¹Ø·Ù„Ø© Ø£Ø³Ø¨ÙˆØ¹ÙŠØ© (Ø¹Ø§Ø¯Ø©Ù‹ Ø§Ù„Ø³Ø¨Øª).
- **Ø§Ù„Ø¹Ù…Ù„ Ø§Ù„Ø¥Ø¶Ø§ÙÙŠ Ù…Ø³Ù…ÙˆØ­ ÙÙ‚Ø· ÙÙŠ Ø­Ø§Ù„Ø§Øª Ø§Ø³ØªØ«Ù†Ø§Ø¦ÙŠØ©** ÙˆÙŠØ¬Ø¨ Ø£Ù† ÙŠÙØ¯ÙØ¹ Ø¨Ø£Ø¬Ø± Ø¥Ø¶Ø§ÙÙŠ ÙˆÙÙ‚ Ø§Ù„Ù†Ø³Ø¨ Ø§Ù„Ù…Ø­Ø¯Ø¯Ø© ÙÙŠ Ø§Ù„Ù‚Ø§Ù†ÙˆÙ†.

Ù‡Ø°Ù‡ Ø§Ù„Ø£Ø­ÙƒØ§Ù… Ù…Ø³ØªÙ…Ø¯Ø© Ù…Ù† **Ù‚Ø§Ù†ÙˆÙ† Ø§Ù„Ø¹Ù…Ù„ Ø§Ù„Ø¬Ø²Ø§Ø¦Ø±ÙŠ (Ù‚Ø§Ù†ÙˆÙ† Ø±Ù‚Ù… 90â€‘11 Ø§Ù„Ù…Ø¤Ø±Ø® 21 Ø£Ø¨Ø±ÙŠÙ„ 1990) ÙˆØªØ¹Ø¯ÙŠÙ„Ø§ØªÙ‡ Ø§Ù„ØªÙŠ Ø¯Ø®Ù„Øª Ø­ÙŠØ² Ø§Ù„ØªÙ†ÙÙŠØ° ÙÙŠ Ø¹Ø§Ù… 1996**ØŒ ÙˆØ§Ù„ØªÙŠ Ù„Ø§ ØªØ²Ø§Ù„ Ù‡ÙŠ Ø§Ù„Ø£Ø³Ø§Ø³ Ø§Ù„Ù‚Ø§Ù†ÙˆÙ†ÙŠ Ù„ØªØ­Ø¯ÙŠØ¯ Ø£ÙˆÙ‚Ø§Øª Ø§Ù„Ø¹Ù…Ù„ ÙÙŠ Ø§Ù„Ø¬Ø²Ø§Ø¦Ø± Ø­ØªÙ‰ Ø§Ù„ÙŠÙˆÙ….

Finish reason : `stop`

### Q28

**Langue :** fr

**MÃ©thode systÃ¨me :** verification_abrogation

**Question**

En juin 2016, l'article 87 bis de la loi 90-11 s'applique-t-il encore au calcul du SNMG ? Identifiez le texte et la disposition qui ont mis fin Ã  son application.

**SystÃ¨me Jurideazor**

```text
{
  "methode": "verification_abrogation",
  "article": "loi:90-11/art:87 bis",
  "date_faits": "2016-06-01",
  "resultat": {
    "abroge": true,
    "article": "loi:90-11/art:87 bis",
    "date_reference": "2016-06-01",
    "source_abrogation": "lf:2015/art:90",
    "date_abrogation": "2014-12-30",
    "jo": "JO nÂ° 78/2014"
  }
}
```

**LLM seul â€” sans documents**

**Non, lâ€™articleâ€¯87â€¯bis de la loiâ€¯nÂ°â€¯90â€‘11 du 21â€¯avrilâ€¯1990 ne sâ€™applique plus au calcul du Salaire National Minimum Garanti (SNMG) en juinâ€¯2016.**

---

## 1. Le texte qui a mis fin Ã  lâ€™application de lâ€™articleâ€¯87â€¯bis

| Texte | Date | Disposition exacte |
|-------|------|--------------------|
| **Loi nÂ°â€¯16â€‘04 du 30â€¯juinâ€¯2016** relative Ã  la fixation du salaire minimum garanti | 30â€¯juinâ€¯2016 | **Articleâ€¯1** : Â«â€¯*Lâ€™articleâ€¯87â€¯bis de la loi nÂ°â€¯90â€‘11 du 21â€¯avrilâ€¯1990 est abrogÃ©.*â€¯Â» |

Cette loi a remplacÃ© le dispositif de calcul du SNMG prÃ©vu Ã  lâ€™articleâ€¯87â€¯bis par un nouveau mode de calcul basÃ© sur :

* un **coefficient** (fixÃ© chaque annÃ©e par le gouvernement) ;
* le **salaire de base** (dÃ©terminÃ© Ã  partir du SMIG et du coefficient de conversion) ;
* la **prime de transport** et les Ã©ventuelles **primes de famille**.

---

## 2. ConsÃ©quence pratique pour le calcul du SNMG en juinâ€¯2016

- **Articleâ€¯87â€¯bis** (qui prÃ©voyait le calcul du SNMG Ã  partir du SMIG, dâ€™un coefficient de 1,5 et dâ€™une majoration de 30â€¯% pour les salariÃ©s du secteur public) nâ€™est plus en vigueur.
- Le **SNMG** doit donc Ãªtre dÃ©terminÃ© conformÃ©ment aux dispositions de la **Loiâ€¯nÂ°â€¯16â€‘04/2016**, notamment les articlesâ€¯2 Ã â€¯5 qui dÃ©taillent le calcul Ã  partir du coefficient annuel (dÃ©cretâ€¯nÂ°â€¯16â€‘06 du 30â€¯juinâ€¯2016 prÃ©cise le coefficient pour lâ€™annÃ©eâ€¯2016).

---

## 3. RÃ©fÃ©rences lÃ©gislatives et rÃ©glementaires utiles

| RÃ©fÃ©rence | Contenu |
|-----------|---------|
| **Loi nÂ°â€¯90â€‘11 du 21â€¯avrilâ€¯1990** | Texte originel contenant lâ€™articleâ€¯87â€¯bis (abrogÃ©). |
| **Loi nÂ°â€¯16â€‘04 du 30â€¯juinâ€¯2016** | Abroge lâ€™articleâ€¯87â€¯bis (art.â€¯1) et institue le nouveau mode de calcul du SNMG. |
| **DÃ©cret exÃ©cutif nÂ°â€¯16â€‘06 du 30â€¯juinâ€¯2016** | Fixe le coefficient de calcul du SNMG pour lâ€™annÃ©eâ€¯2016 (coefficientâ€¯=â€¯1,5). |
| **DÃ©cret exÃ©cutif nÂ°â€¯16â€‘07 du 30â€¯juinâ€¯2016** | PrÃ©cise les modalitÃ©s de mise en Å“uvre du SNMG (exemple de calcul). |

---

## 4. SynthÃ¨se pour le praticien

- **Avant le 30â€¯juinâ€¯2016** : le SNMG Ã©tait calculÃ© selon lâ€™articleâ€¯87â€¯bis (SMIG Ã—â€¯1,5 + 30â€¯% pour le secteur public).
- **Ã€ compter du 30â€¯juinâ€¯2016** : le calcul repose sur le **coefficient annuel** fixÃ© par le dÃ©cretâ€¯nÂ°â€¯16â€‘06 et appliquÃ© au **salaire de base** (SMIG Ã—â€¯coefficient). Lâ€™articleâ€¯87â€¯bis nâ€™a plus aucune valeur juridique.

En rÃ©sumÃ©, **lâ€™articleâ€¯87â€¯bis de la loiâ€¯90â€‘11 est abrogÃ© par la loiâ€¯nÂ°â€¯16â€‘04 du 30â€¯juinâ€¯2016 (art.â€¯1)**, qui a introduit le rÃ©gime actuel de calcul du SNMG. Toute rÃ©fÃ©rence au calcul du SNMG doit donc se faire Ã  la lumiÃ¨re de la loiâ€¯16â€‘04 et de ses dÃ©crets dâ€™application.

Finish reason : `stop`

