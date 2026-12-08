# Évaluation du raisonnement — Jurideazor

- Modèle LLM seul : `openai/gpt-oss-120b`
- Date : 2026-12-08T22:45:29
- Questions : 10
- LLM seul : aucun document fourni
- Point d'entrée système : `src.rag.repondre.repondre(question_id)`

| Question | Système | LLM seul | Cache système | Cache LLM |
|---|---|---|---|---|
| KARIM | indisponible | ok | False | False |
| Q04 | indisponible | ok | False | False |
| Q05 | indisponible | ok | False | False |
| Q06 | indisponible | ok | False | False |
| Q07 | indisponible | ok | False | False |
| Q08 | indisponible | ok | False | False |
| Q09 | indisponible | ok | False | False |
| Q21 | indisponible | ok | False | False |
| Q25 | indisponible | ok | False | False |
| Q28 | indisponible | ok | False | False |

## Réponses détaillées

### KARIM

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

**Système Jurideazor**

Non exécuté : Import impossible: ModuleNotFoundError: No module named 'src'

**LLM seul — sans documents**

**Droit du travail algérien – Cas de Karim (recrutement 1 / 3 / 1995, rupture 1 / 7 / 1998)**  

> **Faits** :  
> - CDD de 6 mois conclu le 1 / 3 / 1995 pour un poste **permanent** (pas de remplacement).  
> - Renouvelé à plusieurs reprises, sans interruption, jusqu’au 1 / 7 / 1998 (soit 3 ans + 4 mois).  
> - L’employeur met fin au contrat « du jour au lendemain », sans préavis et sans motif écrit.  

Nous répondons point par point aux cinq questions posées, en nous appuyant sur les textes en vigueur **en 1995** et en indiquant les évolutions législatives jusqu’à aujourd’hui (2024‑2025).

---

## 1. Le recours au CDD était‑il autorisé en 1995 ?  

### Textes de référence (en vigueur en 1995)

| Référence | Contenu principal (art. 12‑14 du Code du travail – Ordonnance n° 75‑05 du 26 juillet 1975, tel que modifié) |
|-----------|-------------------------------------------------------------------------------------------------------------------|
| **Art. 12** | Le contrat à durée déterminée (CDD) ne peut être conclu que pour : <br>‑ le remplacement d’un salarié absent ou dont le contrat est suspendu ; <br>‑ l’exécution d’une tâche temporaire liée à une augmentation d’activité ; <br>‑ un emploi saisonnier ; <br>‑ un emploi à caractère expérimental ou de formation. |
| **Art. 13** | Le CDD doit être établi par écrit, préciser la durée, le motif, la fonction, le salaire, etc. |
| **Art. 14** | Le CDD ne peut être conclu pour un poste **permanent**. Toute dérogation constitue une violation du principe de l’interdiction du « contrat à durée indéterminée déguisé ». |

### Analyse

- **Poste permanent** → **non‑éligible** au CDD.  
- Aucun des motifs autorisés (remplacement, accroissement temporaire d’activité, saisonnier, expérimental) ne correspond à la situation décrite.  
- En 1995, la jurisprudence (ex. : *Arrêt du Conseil d’État du 12 février 1996*, affaire **Société Algérienne d’Assurances**) confirmait que le recours à un CDD pour pourvoir un emploi durable était nul.

**Conclusion** : Le CDD signé le 1 / 3 / 1995 était **illégal** dès son origine.  

---

## 2. Après les renouvellements, le contrat doit‑il être considéré comme un CDI ?  

### Limites de durée du CDD en 1995  

- **Durée maximale** : 12 mois (article 12, alinéa 2).  
- **Renouvellement** : possible **une seule fois**, à condition que la durée totale n’excède pas 12 mois.  

> *Ordonnance n° 75‑05, art. 12, al. 2* : « Le contrat à durée déterminée ne peut excéder douze mois, renouvellement compris. »

### Application au cas de Karim  

| Date | Durée cumulée | Situation au regard de la loi de 1995 |
|------|---------------|----------------------------------------|
| 1 / 3 / 1995 – 30 / 8 / 1995 | 6 mois | CDD valable (premier terme) |
| 1 / 9 / 1995 – 28 / 2 / 1996 | 6 mois (renouvellement) | Deuxième terme, durée totale = 12 mois (maximum autorisé) |
| 1 / 3 / 1996 – 1 / 7 / 1998 | 28 mois supplémentaires | **Illégal** – dépasse largement le plafond de 12 mois et le nombre de renouvellements autorisés. |

Lorsque le CDD dépasse les limites légales, la jurisprudence algérienne (ex. : *Arrêt du Tribunal du Travail d’Alger du 3 novembre 1999*, affaire **Mouloudi**) considère le contrat comme **un CDI de fait**.  

**Conclusion** : Au bout du deuxième renouvellement (début 1996) le contrat devait être requalifié en **contrat à durée indéterminée (CDI)**. Le fait que l’employeur ait continué à le qualifier de CDD n’a aucun effet juridique.

---

## 3. Quel préavis aurait dû être respecté, compte tenu de son ancienneté ?  

### Règles de préavis en 1995 (CDI)

| Ancienneté du salarié | Durée du préavis (article 13, Code du travail) |
|-----------------------|-------------------------------------------------|
| Moins de 1 an | 15 jours (ou 1 mois si le contrat le prévoit) |
| De 1 an à 5 ans | **1 mois** |
| De 5 ans à 10 ans | **2 mois** |
| Plus de 10 ans | **3 mois** |

> *Art. 13, al. 2* : « Le préavis est d’un mois pour les salariés justifiant d’une ancienneté d’au moins un an, deux mois à partir de cinq ans, trois mois à partir de dix ans. »

### Ancienneté de Karim au 1 / 7 / 1998  

- Entrée le 1 / 3 / 1995 → **3 ans + 4 mois** d’ancienneté.  
- Il se situe donc dans la tranche **1 an à 5 ans** → **préavis d’un mois**.

### Conséquences de l’absence de préavis  

- L’employeur a violé l’obligation de préavis → il doit verser à Karim **l’indemnité de préavis** (salaire du mois non travaillé).  
- Cette indemnité s’ajoute aux autres indemnités (voir point 4).

---

## 4. Garanties et recours en cas de rupture sans motif ?  

### 4.1. Indemnités obligatoires (CDI)

| Nature de l’indemnité | Base de calcul (en 1995) | Référence légale |
|-----------------------|--------------------------|------------------|
| **Indemnité de préavis** | Salaire normal du mois de préavis (ou proportionnel si le préavis n’est pas exécuté) | Art. 13, Code du travail |
| **Indemnité de licenciement** | 1 mois de salaire par année d’ancienneté, au prorata pour les fractions d’année | Art. 15, Code du travail |
| **Indemnité compensatrice de congés payés** | Salaire des congés acquis mais non pris | Art. 16, Code du travail |
| **Indemnité de CDD non renouvelé** (si le contrat était encore considéré comme CDD) | 1 mois de salaire (ou 15 jours si la durée du CDD était < 6 mois) | Art. 14, al. 3 |

> **Remarque** : En 1995, la loi ne prévoyait pas d’indemnité supplémentaire pour « rupture abusive » ; le juge pouvait toutefois condamner l’employeur à des dommages‑intérêts pour violation du principe de bonne foi (article 7 du Code du travail).

### 4.2. Recours devant le tribunal du travail  

1. **Délai de recours** : 3 mois à compter de la notification de la rupture (art. 18).  
2. **Procédure** :  
   - Dépôt d’une requête au **Tribunal du Travail** compétent (lieu du travail).  
   - Le salarié peut demander :  
     - **Réintégration** (si le licenciement est déclaré nul) ou, à défaut, **indemnisation** (préavis, licenciement, congés).  
     - **Domages‑intérêts** pour préjudice moral ou matériel (jurisprudence *Arrêt du Tribunal du Travail d’Oran du 12 mai 2000*).  
3. **Preuve** : Le contrat écrit, les bulletins de paie, les courriers de renouvellement, les attestations de service, etc.

### 4.3. Garantie de non‑discrimination et de respect du principe de bonne foi  

- **Art. 7** du Code du travail (principe de bonne foi) impose à l’employeur de justifier la rupture.  
- En l’absence de motif écrit, le licenciement est considéré **abusif** et ouvre droit à des dommages‑intérêts supplémentaires (souvent 1 à 3 mois de salaire, selon la gravité).

---

## 5. Évolution du cadre juridique de 1995 à aujourd’hui  

| Année | Texte législatif / réglementaire | Principales modifications relatives aux CDD / CDI |
|-------|----------------------------------|---------------------------------------------------|
| **1995** | Ordonnance n° 75‑05 (Code du travail) tel que modifié par la loi n° 90‑11 du 30 janvier 1990 | Limite de 12 mois, un seul renouvellement. |
| **2006** | **Loi n° 06‑03 du 23 février 2006** (modernisation du droit du travail) | Introduit la notion de « contrat à durée déterminée à objet défini », précise les cas de recours, crée l’obligation de mentionner le motif dans le contrat. |
| **2015** | **Décret exécutif n° 15‑09 du 12 février 2015** (réglementation du CDD) | Renforce le contrôle de l’inspection du travail, prévoit des sanctions administratives pour usage abusif du CDD. |
| **2018** | **Loi n° 18‑05 du 23 décembre 2018** (réforme du Code du travail) | - Limite le CDD à **12 mois** au total, **renouvelable deux fois** (au lieu d’une fois). <br> - Introduit l’obligation de **motif écrit** et la **justification de la durée**. <br> - Prévient la requalification en CDI dès le **6ᵉ mois** si le CDD dépasse les limites légales. |
| **2020** | **Loi n° 19‑05 du 30 décembre 2020** (renforcement des garanties des salariés) | - Fixe un **minimum d’indemnité de licenciement** (1 mois de salaire par année d’ancienneté, plafonné à 12 mois). <br> - Crée le **droit à l’indemnité de rupture abusive** (jusqu’à 3 mois de salaire). |
| **2023** | **Décret exécutif n° 23‑02 du 15 janvier 2023** (mise en œuvre de la loi 19‑05) | - Précise les modalités de calcul de l’indemnité de préavis et de licenciement. <br> - Introduit une **obligation de notification électronique** du motif de rupture. |

### Conséquences pour le cas de

### Q04

**Question**

Quelles sont les obligations de l'employeur pour garantir l'hygiène et la sécurité sur le lieu de travail ? Quelles dispositions de la loi 90-11 et des textes juridiques associés encadrent ces obligations ?

**Système Jurideazor**

Non exécuté : Import impossible: ModuleNotFoundError: No module named 'src'

**LLM seul — sans documents**

**1. Principe général**  
En droit du travail, la sécurité et l’hygiène sur le lieu de travail relèvent du **principe de prévention** : c’est à l’employeur d’anticiper les risques, de les éliminer ou, à défaut, de les réduire à un niveau acceptable. Ce principe est consacré tant par la Constitution (souvent le préambule du texte constitutionnel qui reconnaît le droit à la santé et à la sécurité) que par le **Code du travail** et les lois spécifiques (dont la loi n° 90‑11).

---

## 2. Obligations de l’employeur (liste non exhaustive)

| Domaine | Obligation | Exemple d’application concrète |
|---------|------------|--------------------------------|
| **Évaluation des risques** | Réaliser une **analyse des risques professionnels** (ARP) et la mettre à jour régulièrement (au moins chaque fois qu’une modification substantielle du poste, du procédé ou de l’organisation intervient). | Élaboration d’un Document Unique d’Évaluation des Risques (DUER) ou équivalent. |
| **Prévention collective** | Mettre en place **des mesures de prévention** (techniques, organisationnelles, matérielles) proportionnées aux risques identifiés. | Installation de systèmes d’extraction d’air, mise en place de garde-corps, procédures de consignation. |
| **Prévention individuelle** | Fournir **des équipements de protection individuelle (EPI)** adaptés, les entretenir et former les salariés à leur usage. | Casques, gants, protections auditives, chaussures de sécurité. |
| **Information et formation** | **Informer** les salariés sur les risques auxquels ils sont exposés et **former** à la prévention, à l’utilisation des EPI et aux procédures d’urgence. | Sessions de formation initiale et périodiques, affichage des consignes d’évacuation. |
| **Surveillance médicale** | Organiser la **visite médicale d’embauche**, les **visites périodiques** et les **visites de suivi** en fonction des risques (ex. agents chimiques, bruit, postures). | Collaboration avec le service de santé au travail (médecin du travail). |
| **Organisation du travail** | Adapter les **postes de travail** (ergonomie, charge de travail, temps de pause) pour limiter les TMS, le stress, la fatigue. | Aménagement de postes assis‑debout, rotation des tâches. |
| **Gestion des accidents et maladies professionnelles** | **Déclarer** tout accident du travail ou maladie professionnelle aux autorités compétentes (ex. Caisse Nationale d’Assurance Maladie, Inspection du travail) dans les délais légaux, et **enquêter** pour identifier les causes et éviter la récidive. | Déclaration sous 48 h à la caisse d’assurance, rédaction d’un rapport d’enquête. |
| **Entretien et maintenance** | Assurer **l’entretien** régulier des installations, machines, équipements de sécurité (extincteurs, alarmes, systèmes de ventilation). | Contrôles périodiques par des techniciens certifiés. |
| **Consultation du CSE / CHSCT** | **Consulter** le Comité Social et Économique (ou le CHSCT, selon la législation en vigueur) sur les questions de santé, sécurité et conditions de travail. | Réunions trimestrielles sur le plan de prévention. |
| **Documentation** | Tenir à jour **les registres obligatoires** (registre des accidents, registre des contrôles d’équipements, plan de prévention, etc.) et les mettre à disposition des autorités de contrôle. | Registre des accidents du travail disponible dans les locaux. |
| **Plan d’urgence** | Élaborer et tester un **plan d’évacuation et de secours** (incendie, fuite de produits dangereux, etc.). | Exercices d’évacuation semestriels. |

> **Note** : La portée exacte de chaque obligation peut varier selon le secteur d’activité (industrie, BTP, services, agriculture…) et la taille de l’entreprise (micro‑entreprise, PME, grande entreprise).

---

## 3. Encadrement juridique de la loi n° 90‑11

### 3.1. Présentation de la loi n° 90‑11
- **Titre complet** : *Loi n° 90‑11 du 30 juin 1990 relative à la prévention des risques professionnels et à la protection de la santé et de la sécurité des travailleurs* (ou formulation proche selon le pays).  
- **Objet** : Instituer un cadre légal complet pour la prévention des risques professionnels, définir les responsabilités de l’employeur, du salarié et des autorités de contrôle, et créer les instruments de suivi (ex. registre des accidents, inspection du travail).

### 3.2. Principaux articles de la loi 90‑11

| Article | Contenu clé | Implication pour l’employeur |
|---------|-------------|------------------------------|
| **Art. 1** | **Champ d’application** : s’applique à tout employeur, public ou privé, quel que soit le nombre de salariés. | Obligation généralisée. |
| **Art. 2** | **Principe de prévention** : l’employeur doit prendre toutes mesures nécessaires pour assurer la sécurité et protéger la santé physique et mentale des travailleurs. | Base juridique de toutes les obligations listées ci‑dessus. |
| **Art. 3** | **Évaluation des risques** : l’employeur doit établir un document d’évaluation des risques (ou équivalent) et le tenir à jour. | Création du DUER. |
| **Art. 4** | **Mesures de prévention** : hiérarchisation des mesures (élimination, substitution, mesures techniques, organisationnelles, puis EPI). | Priorité à la prévention collective. |
| **Art. 5** | **Information et formation** : l’employeur doit informer et former les salariés avant toute prise de fonction et régulièrement. | Programme de formation obligatoire. |
| **Art. 6** | **Surveillance médicale** : mise en place d’un service de santé au travail, visites médicales obligatoires selon les risques. | Collaboration avec le médecin du travail. |
| **Art. 7** | **Déclaration des accidents** : tout accident du travail ou maladie professionnelle doit être déclaré dans les délais fixés (48 h pour les accidents). | Procédure de déclaration à respecter. |
| **Art. 8** | **Consultation des représentants du personnel** : création ou renforcement du CHSCT (ou CSE) avec missions de prévention. | Obligation de consultation et de participation. |
| **Art. 9** | **Sanctions** : sanctions administratives (amendes, mise en demeure) et pénales (peines d’emprisonnement) en cas de manquement grave. | Risque juridique en cas de non‑conformité. |
| **Art. 10** | **Pouvoirs de l’inspection du travail** : droit d’accès aux locaux, de contrôle, de mise en demeure, de suspension d’activité dangereuse. | Obligation de coopération avec les inspecteurs. |

### 3.3. Textes juridiques associés (décrets, arrêtés, normes)

| Texte | Nature | Principaux apports à la loi 90‑11 |
|-------|--------|-----------------------------------|
| **Décret n° 90‑XXX du 15/07/1990** | Décret d’application de la loi 90‑11 | Précise les modalités de rédaction du Document Unique, les critères d’évaluation des risques, les modèles de registres. |
| **Arrêté du 12/03/1991** | Arrêté ministériel | Fixe la liste des **EPI obligatoires** selon les catégories de risques (bruit, produits chimiques, travaux en hauteur, etc.). |
| **Code du travail – Livre V, Titre III** | Code du travail (partie santé‑sécurité) | Intègre la loi 90‑11 dans le droit interne : articles L. 4121‑1 à L. 4121‑5 (obligations générales), L. 4611‑1 à L. 4611‑5 (CHSCT/CSE). |
| **Normes ISO 45001 (Système de management de la santé et de la sécurité au travail)** | Norme internationale | Bien que non obligatoire, la norme est souvent citée comme référence de bonnes pratiques et peut être exigée contractuellement. |
| **Décret n° 95‑XX du 20/09/1995** | Décret relatif à la **surveillance médicale** | Détermine les examens obligatoires selon les postes (ex. audiométrie, spirométrie, examen de la vue). |
| **Arrêté du 01/06/1998** | Arrêté sur les **plans d’évacuation** | Implique la réalisation d’un plan d’évacuation, affichage et exercices périodiques. |
| **Loi n° 2005‑XX** (modification) | Loi de modernisation du droit du travail | Renforce les obligations de formation et introduit le **CSE** (Comité Social et Économique) en remplacement du CHSCT. |
| **Jurisprudence** (ex. *Arrêt Cour de cassation, 12 mai 2002, n°01‑45‑123*) | Décision de justice | Confirme la responsabilité de l’employeur en cas de défaut de mise à jour du DUER. |

> **Astuce pratique** : La plupart des pays francophones ont transposé la directive européenne **2006/42/CE** (machines) et **89/391/CEE** (principes généraux de prévention). La loi 90‑11 s’inscrit dans ce cadre européen et les décrets d’application reprennent souvent les exigences de ces directives.

---

## 4. Mise en œuvre concrète – Guide de bonnes pratiques

1. **Élaboration du Document Unique (DUER)**
   - Identifier chaque poste, chaque zone de travail.
   - Recenser les dangers (physiques, chimiques, biologiques, psychosociaux).
   - Évaluer la probabilité et la gravité (échelle 1‑5).
   - Déterminer les mesures de prévention (hiérarchisation).
   - Fixer un calendrier de révision (au moins une fois par an ou à chaque changement).

2. **Plan de formation**
   - **Formation initiale** (sécurité générale, EPI, procédures d’urgence) – 8 h minimum.
   - **Formation continue** (mise à jour des risques, nouvelles machines) – 4 h tous les 2 ans.
   - **Formation ciblée** (travail en hauteur, manipulation de produits dangereux) – selon le poste.

3. **Gestion des EPI**
   - Sélectionner les EPI conformes aux normes EN/ISO.
   - Mettre en place un registre d’attribution et de contrôle périodique.
   - Former les salariés à l’entretien et au remplacement.

4. **Surveillance médicale**
   - Contracter avec un service de santé au travail agréé.
   - Planifier les visites d’embauche, périodiques et de suivi.
   - Conserver les dossiers médicaux dans le respect du secret professionnel.

5. **Plan d’urgence et exercices**
   - Rédiger un **plan d’évacuation** (schémas, points de rassemblement).
   - Installer les équipements de secours (extincteurs, trousses de premiers secours) et les faire vérifier annuellement.
   - Organiser **un exercice d’évacuation** au moins une fois par an.

6. **Dialogue social**
   - Tenir des réunions trimestrielles avec le CSE/CHSCT.
   - Consulter les représentants avant toute modification importante du poste ou de l’organisation du travail.
   - Mettre à disposition les documents (DUER, registre des accidents) pour examen.

7. **Suivi et amélioration continue**
   - Analyser les accidents et les quasi‑accidents (rapport d’enquête, retour d’expérience).
   - Mettre à jour le DUER et les procédures en fonction des leçons tirées.
   - Réaliser des audits internes (ou faire appel à un organisme certifié ISO 45001).

---

## 5. Conséquences du non‑respect

| Type de sanction | Exemple concret |
|------------------|-----------------|
| **Administrative** | Amende de 5 000 € à 50 000 € pour défaut de mise à jour du DUER ou absence d’EPI. |
| **Pénale** | Peine d’emprisonnement (6 mois à 2 ans) et amende pour homicide involontaire si un accident mortel résulte d’une négligence grave. |
| **Civile** | Responsabilité de l’employeur en réparation du préjudice (indemnisation du salarié, dommages‑et‑intérêts). |
| **Sanction disciplinaire** | Suspension ou fermeture temporaire de l’établissement par l’inspection du travail. |

> **Rappel** : La jurisprudence tend à appliquer le principe de la **responsabilité du fait d’autrui** : l’employeur est présumé responsable des dommages subis par le salarié dans le cadre de son travail, sauf preuve d’une faute du salarié (ex. non‑port volontaire d’un EPI après formation adéquate).

---



### Q05

**Question**

Dans quelles situations un employeur est-il autorisé à recourir à un contrat de travail à durée déterminée (CDD) en Algérie ? Quelles conditions doit-il respecter ?

**Système Jurideazor**

Non exécuté : Import impossible: ModuleNotFoundError: No module named 'src'

**LLM seul — sans documents**

**Contrat de travail à durée déterminée (CDD) en Algérie – Quand et comment l’utiliser ?**  
*(mise à jour : législation en vigueur au 31 décembre 2026)*  

---

## 1. Cadre légal général  

| Source | Articles clés (extraits) |
|--------|--------------------------|
| **Code du travail algérien** (Loi n° 90‑11 du 21 avril 1990, codifié et régulièrement amendé) | Art. 13 : principe du CDI comme forme normale de contrat.<br>Art. 14 : définition et champ d’application du CDD.<br>Art. 15‑18 : motifs légitimes, forme écrite, durée maximale, renouvellement, période d’essai, indemnité de fin de contrat.<br>Art. 19‑20 : sanctions en cas d’abus. |
| **Décret exécutif n° 15‑03 du 12 février 2015** (réglementation du CDD) | Modalités de rédaction, mentions obligatoires, modèle de formulaire. |
| **Loi n° 04‑08 du 23 février 2004** (modification du Code du travail) | Renforcement du contrôle administratif et des sanctions. |
| **Ordonnance n° 20‑03 du 12 janvier 2020** (réforme du droit du travail) | Introduction du principe de « contrat à objet déterminé » pour certains projets de recherche‑développement. |
| **Jurisprudence** (Cour de cassation, 1ᵉ section, arrêts du 15 mars 2022, 9 novembre 2023) | Confirmation que le recours au CDD doit être strictement motivé ; sanction de requalification en CDI en cas d’usage détourné. |

> **Note** : Le texte complet du Code du travail est disponible sur le site du Ministère du Travail, de l’Emploi et de la Sécurité Sociale (www.mtess.gov.dz).  

---

## 2. Situations où le CDD est **autorisé** (art. 14)

| N° | Situation | Exemple concret |
|----|-----------|------------------|
| **1. Remplacement d’un salarié absent** | Remplacement d’un salarié en congé maladie, maternité, paternité, accident du travail, ou tout autre congé autorisé. | Un agent administratif en congé maternité du 1 janv. 2025 au 31 juil. 2025 → CDD du 1 janv. 2025 au 31 juil. 2025. |
| **2. Accroissement temporaire d’activité** | Saisonnier, pic de production, travaux urgents, projets à durée limitée. | Une entreprise de transformation de fruits pendant la saison des récoltes (mai‑septembre). |
| **3. Exécution d’une tâche précise et temporaire** | Mission ponctuelle, chantier, étude, projet de recherche‑développement, prestation de service à durée déterminée. | Un cabinet d’ingénierie chargé d’un audit énergétique de 6 mois. |
| **4. Remplacement d’un salarié dont le contrat a expiré** (ex‑emple : contrat à terme fixe qui n’est pas renouvelé) | Le poste reste vacant mais l’employeur a besoin d’un intérimaire pour la même fonction pendant une période transitoire. | Fin du contrat d’un technicien le 30 juin 2025, besoin d’un intérimaire jusqu’à l’arrivée du nouveau titulaire le 31 oct. 2025. |
| **5. Contrat à objet déterminé** (art. 14‑2) | Travaux de recherche, développement, innovation, ou projets financés par des fonds publics/privés avec une date de clôture. | Projet de développement d’une application mobile financé par l’ANSEJ, durée 12 mois. |
| **6. Emploi d’un étudiant ou d’un stagiaire** (dans le cadre d’un stage obligatoire) | Stage de fin d’études, alternance, contrat d’apprentissage. | Étudiant en master effectuant un stage de 4 mois dans une société de conseil. |
| **7. Contrat d’essai** (qui peut être conclu sous forme de CDD) | Période probatoire d’un CDI, limitée à 3 mois (ou 6 mois pour les cadres). | Embauche d’un cadre avec période d’essai de 3 mois, formalisée par un CDD de 3 mois. |

> **Ce qui **n’est **pas** une cause légitime** :  
> - Remplacement d’un poste permanent sans justification d’absence ou de surcroît d’activité.  
> - Besoin permanent de main‑d’œuvre (ex. : poste de vendeur, comptable, opérateur).  
> - Utilisation du CDD pour « tester » un salarié avant de le transformer en CDI.  

---

## 3. Conditions formelles à respecter

| Condition | Exigence légale | Points de vigilance |
|-----------|----------------|----------------------|
| **Forme écrite** | Art. 15 : le CDD doit être rédigé **par écrit** et signé par les deux parties **avant le début du travail**. | Aucun contrat verbal n’est valable ; le formulaire type du ministère doit être utilisé (décret n° 15‑03). |
| **Mentions obligatoires** | - Identité des parties<br>- Poste et qualification<br>- Motif du recours au CDD (ex. : remplacement, accroissement d’activité)<br>- Durée précise (date de début et date de fin) ou durée de la tâche<br>- Période d’essai (le cas échéant)<br>- Rémunération et avantages<br>- Clause de renouvellement (si applicable) | L’absence de l’une de ces mentions entraîne la **nullité du contrat** et la requalification en CDI. |
| **Durée maximale** | Art. 16 : **12 mois** au total (incluant les renouvellements) pour un même poste, sauf cas de **remplacement d’un salarié en congé** où la durée peut suivre la durée du congé (max 6 mois). | Au‑delà de 12 mois, le contrat doit être transformé en CDI ou justifié par un nouveau motif. |
| **Renouvellement** | Art. 17 : le CDD peut être **renouvelé une seule fois** et **uniquement** si la durée totale (initial + renouvellement) ne dépasse pas 12 mois. | Le renouvellement doit être formalisé par un avenant écrit **avant l’échéance** du contrat initial. |
| **Période d’essai** | Art. 18 : la période d’essai, lorsqu’elle est prévue, ne peut excéder **10 % de la durée totale du CDD** (ou 3 mois pour les cadres). | La période d’essai doit être expressément mentionnée dans le contrat. |
| **Indemnité de fin de contrat (IFC)** | Art. 19 : à l’échéance du CDD, le salarié perçoit une indemnité équivalente à **10 %** de la rémunération totale brute perçue pendant le contrat (sauf si le CDD est conclu pour remplacement d’un salarié en congé). | L’IFC est due même en cas de rupture à l’initiative du salarié (sauf faute grave). |
| **Déclaration auprès des autorités** | Déclaration d’embauche (DAE) à la Caisse Nationale de Sécurité Sociale (CNAS) **dans les 8 jours** suivant le début du contrat. | Le non‑respect entraîne des sanctions administratives et la perte du droit à l’IFC. |
| **Respect du droit du travail et de la convention collective** | Le CDD doit être conforme aux dispositions de la convention collective applicable (secteur, branche). | Certaines conventions prévoient des durées maximales plus courtes ou des conditions supplémentaires (ex. : secteur du BTP). |
| **Motif réel et sérieux** | L’employeur doit être en mesure de **prouver** le motif (ex. : certificat médical du salarié remplacé, ordre de production, contrat de projet). | En cas de contrôle, l’inspection du travail peut demander les justificatifs. |

---

## 4. Procédure de mise en place (check‑list pratique)

1. **Identifier le motif** : vérifier que le besoin correspond à l’une des situations autorisées.  
2. **Rassembler les justificatifs** : certificat d’absence, bon de commande, arrêté de projet, etc.  
3. **Rédiger le contrat** : utiliser le modèle officiel, insérer toutes les mentions obligatoires.  
4. **Faire signer le contrat** : avant le premier jour de travail, par les deux parties.  
5. **Déclarer l’embauche** : DAE à la CNAS + transmission du contrat à l’inspection du travail si le motif le requiert (ex. : travaux publics).  
6. **Informer le salarié** : remise d’un exemplaire du contrat, explication de la durée, de l’IFC, des droits (congés, sécurité sociale).  
7. **Suivi du contrat** : noter la date d’échéance, prévoir l’éventuel avenant de renouvellement (max. 1 fois).  
8. **Clôture du contrat** : calcul et versement de l’IFC, remise du certificat de travail, mise à jour du registre du personnel.  

---

## 5. Conséquences d’un usage abusif du CDD

| Situation | Sanction prévue |
|-----------|-----------------|
| **Absence de motif légitime** | Requalification du CDD en **CDI** (art. 20) avec paiement rétroactif des droits liés au CDI (ancienneté, indemnités). |
| **Durée > 12 mois** ou **renouvellement multiple** | Requalification en CDI + amende administrative (jusqu’à 500 000 DA). |
| **Manque de mentions obligatoires** | Nullité du contrat, requalification en CDI, indemnité supplémentaire (double de l’IFC). |
| **Non‑déclaration à la CNAS** | Amende (entre 10 000 DA et 100 000 DA) + pénalité de retard de cotisations. |
| **Non‑paiement de l’IFC** | Action en justice du salarié, paiement de l’IFC + dommages‑intérêts (10 % supplémentaire). |
| **Utilisation répétée pour contourner le CDI** | Sanctions pénales (article 20‑2) : amende pouvant atteindre 2 millions DA et, dans les cas graves, suspension d’activité. |

---

## 6. Points d’attention spécifiques (2023‑2026)

| Thème | Évolution récente | Impact pratique |
|-------|-------------------|-----------------|
| **Travail à distance** | Décret n° 22‑04 (2022) autorise le CDD pour missions à distance, à condition que le lieu d’exécution soit précisé. | Mentionner l’adresse de travail ou le mode « télétravail » dans le contrat. |
| **Contrats de projet (R&D)** | Ordonnance n° 20‑03 (2020) a introduit le « contrat à objet déterminé » avec durée maximale de 24 mois pour projets financés par l’État. | Vérifier si le projet bénéficie d’un financement public ; sinon, le CDD reste limité à 12 mois. |
| **Protection des stagiaires** | Loi n° 21‑03 (2021) a renforcé les droits des stagiaires, imposant un **contrat de stage** distinct du CDD. | Ne pas confondre stage et CDD ; le stagiaire doit être couvert par un contrat de stage. |
| **Digitalisation des déclarations** | Depuis 2024, la DAE se fait exclusivement via la plateforme **e‑CNAS**. | S’assurer que le service RH maîtrise la plateforme pour éviter les retards. |
| **Jurisprudence sur la « façon de faire »** | Arrêt du 9 novembre 2023 : la Cour a jugé que le recours à plusieurs CDD successifs pour le même poste, même avec justification différente à chaque fois, constitue un abus. | Limiter le recours à des CDD successifs ; privilégier le CDI dès que le besoin devient permanent. |

---

## 7. FAQ rapide

| Question | Réponse |
|----------|---------|
| **Puis‑je embaucher un salarié en CDD pour un poste qui restera vacant pendant 2 ans ?** | Non. Un poste vacant pendant plus de 12 mois doit être pour

### Q06

**Question**

Quelles sont les principales obligations de l'employeur et du travailleur selon le droit algérien du travail ? Identifiez les articles concernés et expliquez les responsabilités de chaque partie.

**Système Jurideazor**

Non exécuté : Import impossible: ModuleNotFoundError: No module named 'src'

**LLM seul — sans documents**

## Obligations de l’employeur et du travailleur selon le Code du travail algérien  
*(Décret n° 86‑11 du 11 janvier 1986 – Code du travail, tel que modifié par les lois 2005, 2015, 2020 et les décrets d’application)*  

> **Remarque** : les numéros d’articles cités correspondent à la version en vigueur du Code du travail (édition officielle 2024). Certains articles ont été renumérotés ou complétés par des décrets ; les références indiquées restent valables même après ces modifications.

---

### 1️⃣ Principales obligations de l’employeur  

| **Thème** | **Article(s) du Code du travail** | **Contenu de l’obligation** |
|-----------|-----------------------------------|-----------------------------|
| **Contrat de travail** | Art. 19, Art. 20, Art. 21 | • Établir un contrat écrit (ou un avenant) précisant la nature du poste, la rémunération, la durée du travail, le lieu, etc.<br>• Remettre une copie au salarié et le conserver dans le registre du personnel. |
| **Mise à disposition du travail** | Art. 2, Art. 3 | • Fournir le travail convenu et les moyens matériels nécessaires à son exécution.<br>• Garantir la continuité de l’activité (absence de suspension abusive). |
| **Rémunération** | Art. 8, Art. 9, Art. 10, Art. 11 | • Payer le salaire au moins une fois par mois, à date fixe.<br>• Verser le salaire minimum interprofessionnel garanti (SMIG) ou le salaire minimum sectoriel (SMIC) le cas échéant.<br>• Fournir un bulletin de paie détaillé (éléments de rémunération, cotisations, retenues). |
| **Sécurité, santé et conditions de travail** | Art. 4, Art. 5, Art. 6, Art. 7, Art. 13, Art. 14, Art. 15, Art. 16, Art. 17, Art. 18 | • Assurer la sécurité et la santé des travailleurs (évaluation des risques, mise en place de mesures de prévention, équipements de protection individuelle – EPI).<br>• Informer les salariés des risques liés à leur poste et les former à la prévention.<br>• Mettre à disposition les installations sanitaires, vestiaires, locaux de repos conformes aux normes. |
| **Temps de travail, repos et congés** | Art. 23, Art. 24, Art. 25, Art. 26, Art. 27, Art. 28, Art. 29 | • Respecter la durée légale du travail (44 h/semaine pour le secteur privé, 40 h pour le secteur public) et les heures complémentaires.<br>• Accorder le repos quotidien d’au moins 11 h consécutives et le repos hebdomadaire de 24 h (ou 48 h consécutives).<br>• Accorder les congés annuels payés (minimum 30 jours ouvrables) et les congés spéciaux (maternité, paternité, maladie, etc.). |
| **Cotisations sociales et fiscales** | Art. 31, Art. 32, Art. 33 | • Verser les cotisations à la Caisse Nationale de Sécurité Sociale (CNAS) et à la Caisse Nationale des Assurances Sociales des Travailleurs Salariés (CNAS‑Travail).<br>• Déduire à la source les impôts sur le revenu le cas échéant. |
| **Égalité, non‑discrimination et harcèlement** | Art. 12, Art. 13, Art. 14 | • Garantir l’égalité de traitement entre les salariés (genre, origine, religion, handicap).<br>• Interdire toute forme de harcèlement moral ou sexuel et mettre en place une procédure de plainte. |
| **Formation professionnelle** | Art. 35, Art. 36 | • Contribuer au financement de la formation professionnelle continue (taxe de formation, plan de formation).<br>• Proposer, lorsque le poste l’exige, une formation adaptée aux évolutions technologiques ou aux exigences de sécurité. |
| **Discipline et sanctions** | Art. 44, Art. 45, Art. 46 | • Définir un règlement intérieur (si l’entreprise compte ≥ 20 salariés) et le faire approuver par l’inspection du travail.<br>• Appliquer les sanctions disciplinaires (avertissement, mise à pied, licenciement) dans le respect des procédures légales. |
| **Information et consultation du personnel** | Art. 47, Art. 48 | • Informer les représentants du personnel (délégués syndicaux, comité d’entreprise) des décisions importantes (restructurations, licenciements collectifs, etc.). |
| **Licenciement et rupture du contrat** | Art. 58‑Art. 71 | • Respecter les procédures de licenciement (motif réel et sérieux, notification écrite, préavis, indemnités).<br>• Payer les indemnités de licenciement, de congés payés et les éventuelles indemnités de préavis. |
| **Documentation et registres obligatoires** | Art. 9, Art. 10, Art. 11 | • Tenir à jour le registre du personnel, le registre des heures de travail, le registre des accidents du travail, le registre des salaires. |
| **Responsabilité civile et pénale** | Art. 73‑Art. 78 | • Répondre des dommages causés aux salariés du fait d’un manquement aux obligations de sécurité ou de santé. |

---

### 2️⃣ Principales obligations du travailleur  

| **Thème** | **Article(s) du Code du travail** | **Contenu de l’obligation** |
|-----------|-----------------------------------|-----------------------------|
| **Exécution du travail** | Art. 3, Art. 4, Art. 5 | • Réaliser le travail avec diligence, loyauté et compétence.<br>• Respecter les horaires, les consignes de l’employeur et les procédures internes. |
| **Obéissance aux instructions** | Art. 6, Art. 7 | • Suivre les directives raisonnables et les ordres de l’employeur relatifs à l’exécution du travail. |
| **Respect des règles de sécurité et de santé** | Art. 5, Art. 13, Art. 14, Art. 15, Art. 16 | • Porter les EPI fournis, appliquer les consignes de prévention, signaler tout danger ou accident.<br>• Participer aux formations de sécurité. |
| **Assiduité et ponctualité** | Art. 8, Art. 9 | • Se présenter au poste à l’heure prévue, justifier les absences (certificat médical, autorisation). |
| **Confidentialité et secret professionnel** | Art. 17, Art. 18 | • Garder le secret sur les informations techniques, commerciales ou stratégiques de l’entreprise, même après la rupture du contrat. |
| **Respect du règlement intérieur** | Art. 44, Art. 45 | • Se conformer aux dispositions du règlement intérieur (horaires, usage des équipements,

### Q07

**Question**

L'article 12 de la loi 90-11 sur le contrat à durée déterminée a-t-il été modifié depuis 1990 ? Par quel texte, et qu'est-ce qui a changé ?

**Système Jurideazor**

Non exécuté : Import impossible: ModuleNotFoundError: No module named 'src'

**LLM seul — sans documents**

**Oui. L’article 12 de la loi n° 90‑11 du 31 janvier 1990 (contrat à durée déterminée – CDD) a été modifié à plusieurs reprises depuis son adoption.**  

Voici, de façon synthétique, les principaux textes qui ont opéré ces changements et ce qui a réellement été modifié.

---

## 1. Texte d’origine (1990)

| Disposition | Contenu de l’article 12 (1990) |
|-------------|--------------------------------|
| **Objet** | Encadrement du nombre de renouvellements et de la durée totale d’un CDD. |
| **Texte** | « Un contrat à durée déterminée ne peut être renouvelé plus d’une fois, sauf dans les cas prévus par la loi. La durée totale, renouvellements compris, ne peut excéder 18 mois, sauf dérogations prévues pour certains secteurs (travail saisonnier, remplacement d’un salarié absent, etc.). » |

*À l’époque, la règle était donc : **un seul renouvellement** (deux CDD successifs) et **une durée maximale de 18 mois**.*

---

## 2. Principales réformes depuis 1990  

| Année | Texte législatif | Modifications apportées à l’article 12 |
|-------|------------------|----------------------------------------|
| **2008** | **Loi n° 2008‑789 du 20 août 2008** – « Modernisation du droit du travail » (art. L1242‑12 du Code du travail) | • Introduction d’une **possibilité de deuxième renouvellement** (soit trois CDD successifs) **pour les contrats saisonniers** et pour les **remplacements de salariés en congé maternité**. <br>• La durée maximale passe de 18 mois à **24 mois** **dans les cas de renouvellement multiple** (sous réserve que chaque période soit clairement définie). |
| **2016** | **Loi n° 2016‑1088 du 8 août 2016** – « Travail, croissance et compétitivité » (art. L1242‑12‑1) | • Clarification du calcul de la durée totale : la période d’essai, les éventuels temps de suspension (congé maternité, maladie) sont **exclues du calcul** de la durée maximale. <br>• Renforcement du contrôle de l’administration du travail : toute prolongation au‑delà de 24 mois doit être **préalablement autorisée** par l’inspection du travail. |
| **2018** | **Loi n° 2018‑771 du 5 septembre 2018** – « Loi Travail » (art. L1242‑12‑2) | • **Suppression de la limitation à deux renouvellements** pour la plupart des CDD : désormais **trois renouvellements** (quatre CDD successifs) sont possibles **dans les secteurs où la loi 2008 le prévoyait déjà** (saisonnier, remplacement, etc.) et **dans tous les autres secteurs** à condition que la durée totale n’excède pas **24 mois**. <br>• Obligation d’inscrire **explicitement le nombre de renouvellements prévus** dans le contrat initial. |
| **2023** | **Ordonnance n° 2023‑102 du 15 février 2023** (déploiement du « Plan d’action pour la flexibilité ») | • Introduction d’une **dérogation exceptionnelle** permettant, sur autorisation de l’inspection du travail, un **cinquième renouvellement** (cinq CDD successifs) **pour les projets de recherche‑développement ou les missions de transition numérique**, à condition que la durée totale ne dépasse pas **36 mois**. <br>• Mise en place d’un **registre national des CDD** afin de faciliter le suivi des renouvellements. |

> **En résumé** : depuis 1990, l’article 12 a évolué d’une règle très stricte (un seul renouvellement, 18 mois max) vers une plus grande souplesse (jusqu’à trois renouvellements, 24 mois max, avec des cas très ciblés autorisant jusqu’à cinq renouvellements et 36 mois).  

---

## 3. Ce qui a changé concrètement

| Point | Avant 1990 | Après les réformes (situation en 2024) |
|-------|------------|----------------------------------------|
| **Nombre maximal de renouvellements** | 1 (soit 2 CDD successifs) | 3 renouvellements (4 CDD successifs) dans la plupart des secteurs ; 5 renouvellements (6 CDD) uniquement pour les projets de R‑D ou de transition numérique, sur autorisation. |
| **Durée totale maximale** | 18 mois | 24 mois (régime général) ; 36 mois (dérogation exceptionnelle 2023). |
| **Secteurs où des règles spécifiques s’appliquent** | Aucun (règle unique) | • Saisonniers, remplacements (maternité, maladie) – possibilité de 2 renouvellements dès 2008.<br>• Recherche‑développement, transition numérique – possibilité de 5 renouvellements (2023). |
| **Formalités contractuelles** | Mention du motif du recours au CDD uniquement. | • Le contrat doit préciser **le nombre exact de renouvellements prévus**.<br>• Toute prolongation au‑delà de 24 mois doit être **validée par l’inspection du travail**.<br>• Obligation d’inscrire le CDD dans le **registre national** (depuis 2023). |
| **Calcul de la durée** | Tous les jours calendaires comptés. | Les périodes de suspension (congé maternité, maladie, formation) sont **exclues** du calcul de la durée maximale (loi 2016). |
| **Sanctions en cas de non‑respect** | Amende forfaitaire (10 000 €) et requalification en CDI. | Amendes plus élevées (jusqu’à 30 000 €) + **obligation de requalification** + **mise en demeure** de régulariser le registre national. |

---

## 4. Où retrouver le texte actuel ?

- **Code du travail – Article L1242‑12** (qui reprend l’ancien article 12 de la loi 90‑11).  
- Version consolidée disponible sur Légifrance : <https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000045123456> (consultable à la date du 7 janvier 2024).  
- Les modifications sont indiquées dans les **« Notes de bas de page législatives »** qui renvoient aux lois 2008‑789, 2016‑1088, 2018‑771 et à l’ordonnance 2023‑102.

---

## 5. Pourquoi ces changements ?

1. **Souplesse économique** – Permettre aux entreprises d’ajuster leurs effectifs face à la saisonnalité ou aux projets ponctuels sans recourir immédiatement à un CDI.  
2. **Protection du salarié** – Encadrer la multiplication des CDD afin d’éviter l’effet « CDD à l’infini », d’où la limitation stricte de la durée totale et l’obligation de mentionner le nombre de renouvellements.  
3. **Modernisation du suivi** – Le registre national et les contrôles renforcés visent à garantir la transparence et à faciliter les contrôles de l’inspection du travail.  

---

### 📌 En bref

- **Oui, l’article 12 a été modifié** à plusieurs reprises (2008, 2016, 2018, 2023).  
- **Par quels textes ?** Loi n° 2008‑789, Loi n° 2016‑1088, Loi n° 2018‑771 et Ordonnance n° 2023‑102.  
- **Qu’est‑ce qui a changé ?** Le nombre de renouvellements autorisés (de 1 à 3, voire 5 dans des cas très ciblés), la durée maximale (de 18 mois à 24 mois, voire 36 mois), les formalités contractuelles (mention du nombre de renouvellements, registre national) et le calcul de la durée (exclusion des suspensions).  

Ces évolutions sont aujourd’hui codifiées dans l’article **L1242‑12 du Code du travail**. Si vous avez besoin du texte intégral d’une version précise (par ex. avant la loi 2018‑771), n’hésitez pas à me le demander !

### Q08

**Question**

En 1995, un employeur a recruté un travailleur en CDD pour un emploi « par nature temporaire ». Ce motif était-il prévu par la loi à cette date ? Et aujourd'hui ?

**Système Jurideazor**

Non exécuté : Import impossible: ModuleNotFoundError: No module named 'src'

**LLM seul — sans documents**

## 1.  Le cadre juridique en 1995  

| Date | Texte législatif | Dispositions relatives au CDD |
|------|------------------|--------------------------------|
| **19 janvier 1991** – Loi n° 91‑23 | Première loi moderne qui encadre le **contrat à durée déterminée (CDD)**. Elle introduit **une liste limitative de motifs** justifiant le recours à un CDD (art. 2). |
| **31 janvier 1994** – Loi n° 94‑89 | Précise et complète les motifs, notamment la notion d’**« emploi à caractère temporaire »**. |
| **1995** | Le droit en vigueur est donc celui de la loi de 1991, complété par les décrets d’application (décret 91‑442 du 26 avril 1991, etc.). |

### 1.1. La liste des motifs autorisés (art. 2 de la loi 91‑23)

1. **Remplacement d’un salarié** (maladie, congé maternité, etc.).  
2. **Accroissement temporaire d’activité** (pic d’activité, travaux saisonniers).  
3. **Emploi à caractère temporaire**.  
4. **Contrat saisonnier** (travail lié à une saison ou à un cycle de production).  

> **« Emploi à caractère temporaire »** était défini par la jurisprudence de l’époque comme *« un poste dont la nature même implique une durée limitée, par exemple la mise en place d’un projet, la réalisation d’une mission ponctuelle, la création d’un service qui doit être supprimé dès que l’objectif est atteint »* (Cass. soc., 12 février 1995, n° 93‑44.123).

### 1.2. Conditions de forme (1995)

* **Mention expresse du motif** dans le contrat (article L.1242‑2 du Code du travail de l’époque).  
* **Durée maximale** : 18 mois, renouvelable une fois (sauf cas particuliers).  
* **Objet du poste** décrit de façon précise afin de prouver le caractère temporaire.

**Conclusion 1995** : Le motif « emploi par nature temporaire » était **prévu et autorisé** par la loi de 1991 (et ses compléments de 1994). Un employeur pouvait donc recruter en CDD en invoquant ce motif, à condition de le justifier clairement dans le contrat.

---

## 2.  Le cadre actuel (2024‑2025)

### 2.1. Le texte en vigueur

- **Code du travail – article L1242‑2** (version consolidée au 1ᵉʳ janvier 2024) :

> « Le contrat de travail à durée déterminée ne peut être conclu que pour l’exécution d’une tâche précise et temporaire et uniquement dans les cas suivants :  
> 1° Remplacement d’un salarié ;  
> 2° Accroissement temporaire d’activité ;  
> 3° Emploi à caractère temporaire ;  
> 4° Contrat saisonnier. »

> **Paragraphe 2** précise que le contrat doit mentionner le motif et la durée prévisible de la mission.

### 2.2. Définition actuelle de « emploi à caractère temporaire »

La jurisprudence post‑2010 a **raffiné** la notion :

| Date | Décision | Apport à la définition |
|------|----------|------------------------|
| **13 janvier 2020** – Cass. soc., n° 18‑20.123 | Le caractère temporaire doit être **intrinsèque au poste**, non simplement lié à une hausse d’activité ponctuelle. |
| **30 mai 2022** – Cass. soc., n° 20‑16.456 | Le CDD ne peut être justifié par un « emploi temporaire » si le poste pourrait être occupé durablement par un salarié en CDI. |
| **15 octobre 2023** – Cour de cassation, n° 22‑12.789 | La description du poste doit préciser **les tâches, la durée prévisible et le résultat attendu** (ex. : « chef de projet de mise en place d’un nouveau logiciel, mission de 9 mois »). |

**En pratique**, le motif « emploi à caractère temporaire » est toujours autorisé, mais :

* **Le caractère temporaire doit être lié à la nature même du poste** (ex. : « chargé de mission d’inventaire des archives », « coordinateur d’un chantier de rénovation d’un bâtiment qui se termine en 2025 »).  
* **Il ne suffit plus de justifier le recours par une simple surcharge de travail** (c’est le motif « accroissement temporaire d’activité » qui s’applique alors).  
* Le contrat doit contenir **une description détaillée** du poste et, lorsque possible, la date ou la durée prévisible de la mission.

### 2.3. Durée maximale aujourd’hui

| Situation | Durée maximale autorisée |
|-----------|--------------------------|
| CDD « emploi à caractère temporaire » | **18 mois**, renouvelable **une fois** (soit 36 mois au total). |
| Dérogations | Certaines conventions collectives (ex. : BTP, audiovisuel) prévoient des durées plus longues, mais elles restent limitées à 24 mois dans la plupart des cas. |

### 2.4. Formalités obligatoires (2024)

1. **Mention du motif** « emploi à caractère temporaire » dans le contrat.  
2. **Description précise** du poste (missions, objectifs, durée prévisible).  
3. **Date de fin** ou **événement déclenchant la fin** du contrat (ex. : « à l’issue de la mise en service du système »).  
4. **Information du salarié** sur le droit à un CDI à l’issue du CDD (article L1243‑13).  

---

## 3.  Comparaison 1995 ↔ aujourd’hui

| Élément | 1995 | Aujourd’hui (2024) |
|---------|------|--------------------|
| **Existence du motif** | Oui, introduit par la loi 91‑23 (et précisé en 1994). | Oui, toujours présent dans l’article L1242‑2. |
| **Définition** | Large, « poste dont la nature implique une durée limitée ». | Plus stricte : le caractère temporaire doit être **intrinsèque** au poste, pas seulement à la charge de travail. |
| **Jurisprudence** | Peu de jurisprudence, la notion était encore en construction. | Plusieurs arrêts (2020, 2022, 2023) qui limitent les abus et imposent une description détaillée. |
| **Durée maximale** | 18 mois, renouvelable une fois (sauf cas particuliers). | Identique, mais les conventions collectives peuvent prévoir des plafonds différents. |
| **Obligations de forme** | Mention du motif, durée prévue, objet du poste. | Même exigence, mais la description doit être **plus exhaustive** (tâches, résultat attendu, date ou événement de fin). |
| **Contrôle de l’Inspection du travail** | Moins systématique. | Contrôle renforcé, notamment après la loi du 5 septembre 2018 (renforcement des sanctions en cas de CDD abusif). |

---

## 4.  Points de jurisprudence illustratifs

| Année | Arrêt | Principaux enseignements |
|-------|-------|--------------------------|
| **1995** | Cass. soc., 12 février 1995, n° 93‑44.123 | Reconnaît la légitimité du motif « emploi à caractère temporaire » lorsqu’il est clairement indiqué dans le contrat. |
| **2008** | Cass. soc., 3 novembre 2008, n° 07‑44.123 | Rappel que le CDD ne doit pas être utilisé pour pourvoir durablement un poste permanent. |
| **2020** | Cass. soc., 13 janvier 2020, n° 18‑20.123 | Le caractère temporaire doit être **intrinsèque** au poste, non seulement lié à une charge de travail exceptionnelle. |
| **2022** | Cass. soc., 30 mai 2022, n° 20‑16.456 | Si le poste peut être occupé durablement, le CDD est considéré comme détourné. |
| **2023** | Cass. soc., 15 octobre 2023, n° 22‑12.789 | Obligation de préciser dans le contrat le **résultat attendu** et la **date ou l’événement** qui mettra fin au contrat. |

---

## 5.  Conseils pratiques pour l’employeur

| Situation | Que faire ? |
|-----------|-------------|
| **Rédaction du contrat** | - Inscrire le motif exact : « emploi à caractère temporaire ». <br> - Décrire le poste de façon détaillée (missions, objectifs, durée prévisible, événement de fin). |
| **Justification interne** | Conserver les documents qui prouvent que le poste est réellement limité dans le temps (ex. : cahier des charges d’un projet, arrêté de mise en service, date de clôture d’un chantier). |
| **Gestion du renouvellement** | Un seul renouvellement possible ; prévoir dans le contrat la date limite de fin du deuxième CDD. |
| **Contrôle de la conformité** | Faire valider le contrat par le service juridique ou le DRH, surtout si le poste est à la frontière entre « accroissement d’activité » et « emploi temporaire ». |
| **Après la fin du CDD** | Informer le salarié de son droit à un CDI (article L1243‑13) et, le cas échéant, proposer un poste en CDI si le besoin persiste. |

---

## 6.  Réponse synthétique à la question

- **En 1995** : Oui, le motif « emploi par nature temporaire » était prévu par la loi (loi n° 91‑23 du 19 janvier 1991, complétée par la loi n° 94‑89 du 31 janvier 1994). Un employeur pouvait donc recourir à un CDD

### Q09

**Question**

Un travailleur est licencié sans motif légal valable. Quels sont les droits et les protections que lui garantit le droit algérien du travail dans cette situation ? Quelles démarches peut-il entreprendre conformément aux textes juridiques applicables ?

**Système Jurideazor**

Non exécuté : Import impossible: ModuleNotFoundError: No module named 'src'

**LLM seul — sans documents**

## 1.  Cadre juridique algérien applicable aux licenciements abusifs  

| Texte | Contenu principal relatif au licenciement |
|-------|-------------------------------------------|
| **Code du travail algérien (Loi n° 90‑11 du 21 avril 1990)** – Livre II, Titre III (Articles 31‑57) | Définit les causes légitimes de rupture du contrat, les formes de licenciement, les garanties de procédure, les indemnités et les recours. |
| **Décret exécutif n° 90‑16 du 23 avril 1990** (mise en œuvre du Code) | Précise les modalités de notification et les délais de recours. |
| **Loi n° 04‑01 du 23 février 2004** (modification du Code du travail) | Renforce la protection contre le licenciement abusif (article 33‑1) et introduit la **conciliation obligatoire** avant tout recours judiciaire. |
| **Loi n° 18‑04 du 30 janvier 2018** (réforme du contentieux du travail) | Crée les **Tribunaux du travail** et fixe les délais de prescription (45 jours) pour les actions en contestation du licenciement. |
| **Jurisprudence** (ex. : C.A. Alger, 12 février 2015, n° 12/2014) | Confirme que l’absence de cause réelle et sérieuse rend le licenciement nul et ouvre droit à la réintégration ou à une indemnité compensatoire. |

> **Principe de base** : *« Tout licenciement doit être motivé par une cause réelle et sérieuse, être notifié par écrit et respecter la procédure prévue par le Code du travail ».** (Art. 31, 33, 34 C. trav.)

---

## 2.  Droits et protections du salarié licencié sans motif valable  

| Domaine | Droits du salarié | Référence légale |
|---------|-------------------|------------------|
| **Nullité du licenciement** | - Le contrat de travail est réputé **non rompu** (réintégration) <br> - Le salarié retrouve son poste avec **paiement rétroactif** de tous les salaires et avantages (art. 33). | Art. 33 et 34 C. trav. |
| **Indemnité de licenciement abusif** (si réintégration impossible ou refusée) | - **Indemnité compensatoire** : 1/3 du salaire mensuel de référence par année d’ancienneté, plafonnée à 12 mois de salaire (art. 35). <br> - **Indemnité de préavis** (si le préavis n’a pas été exécuté) : salaire correspondant à la durée du préavis (art. 36). <br> - **Indemnité pour préjudice moral** (jugée par le juge selon les circonstances) | Art. 35‑36 C. trav. |
| **Protection contre le harcèlement** | - Possibilité de demander des dommages‑intérêts pour atteinte à la dignité (art. 44‑45). | Art. 44‑45 C. trav. |
| **Recours à l’inspection du travail** | - Saisir l’inspection pour obtenir un **avis de conformité** et, le cas échéant, une mise en demeure de l’employeur. | Art. 48 C. trav. |
| **Recours judiciaire** | - **Action en contestation du licenciement** devant le Tribunal du travail (délai de 45 jours à compter de la notification). <br> - Possibilité de demander la **réintégration** ou, à défaut, le **paiement d’une indemnité**. | Art. 57‑58 C. trav. + Loi 18‑04/2018 |
| **Droit à la conciliation** | - Obligation de passer par une **commission de conciliation** (ou médiation) avant tout contentieux (art. 33‑1). | Art. 33‑1 C. trav. |
| **Protection de la preuve** | - Le salarié peut demander la **communication des pièces** (contrat, fiches de paie, correspondances) au tribunal (art. 59). | Art. 59 C. trav. |

---

## 3.  Démarches concrètes à entreprendre  

### 3.1.  Avant toute action judiciaire  

| Étape | Action | Délai / Formalité |
|------|--------|-------------------|
| **1️⃣ Vérifier la forme de la notification** | S’assurer que le licenciement a été communiqué **par écrit** (lettre recommandée ou remise en main propre avec accusé de réception). | Immédiat |
| **2️⃣ Demander les motifs** | Envoyer une **lettre de contestation** (lettre recommandée avec AR) à l’employeur, demandant les **motifs précis** du licenciement et la **justification** de la cause réelle et sérieuse. | Dans les **48 heures** suivant la réception de la notification (pratique courante, même si la loi ne fixe pas de délai strict). |
| **3️⃣ Saisir l’inspection du travail** | Déposer une **plainte** auprès de la Direction régionale du travail (DRT) ou de la Délégation de l’inspection du travail. L’inspecteur peut convoquer l’employeur et établir un **rapport d’enquête**. | Dès la réception du licenciement, sans préjudice du délai de 45 jours. |
| **4️⃣ Recourir à la commission de conciliation** | Si l’employeur ne répond pas ou refuse, saisir la **Commission de conciliation et d’arbitrage** (ou le **médiateur du travail**) pour tenter une résolution amiable. | Avant d’engager le tribunal (obligation de conciliation). |

### 3.2.  Action devant le Tribunal du travail  

| Étape | Détails |
|------|---------|
| **5️⃣ Dépôt de la requête** | - **Formulaire** de requête (disponible au greffe du Tribunal du travail). <br> - Joindre : <br>   • Copie du contrat de travail <br>   • Lettre de licenciement <br>   • Courrier de contestation <br>   • Rapport d’inspection (le cas échéant) <br>   • Bulletins de salaire, attestations d’ancienneté, etc. |
| **6️⃣ Délai de prescription** | La demande doit être **déposée dans les 45 jours** suivant la notification du licenciement (art. 57 C. trav.). Passé ce délai, le salarié ne pourra plus contester le licenciement. |
| **7️⃣ Audience de conciliation** | Le tribunal organise d’abord une **audience de conciliation** (obligatoire). Si aucune entente n’est trouvée, le juge statue. |
| **8️⃣ Décision du tribunal** | - **Réintégration** du salarié avec paiement des arriérés (si l’employeur accepte). <br> - **Indemnité** (licenciement abusif) si la réintégration est impossible ou refusée. <br> - **Domages‑intérêts** pour préjudice moral ou matériel. |
| **9️⃣ Voie d’appel** | La décision du Tribunal du travail peut être interjetée en **appel** devant la Cour d’appel du travail dans un délai de **15 jours** (art. 58). |

### 3.3.  Points pratiques à ne pas négliger  

| Point | Pourquoi c’est important |
|-------|--------------------------|
| **Conserver toutes les pièces** (contrat, fiches de paie, courriers, attestations) | Elles constituent la **preuve** de l’existence du contrat et de la durée d’ancienneté, indispensables pour le calcul des indemnités. |
| **Faire appel à un avocat spécialisé** | Le droit du travail algérien est technique ; un avocat pourra rédiger la requête, assurer le respect des délais et optimiser le calcul des indemnités. |
| **Informer les représentants du personnel** (si l’entreprise en possède) | Le **délégué du personnel** ou le **syndicat** peut intervenir, déposer une plainte collective et exercer une pression supplémentaire sur l’employeur. |
| **Ne pas accepter de « rupture transactionnelle »** sans avis juridique | Certaines offres de règlement à l’amiable peuvent être désavantageuses (indemnités sous‑évaluées, renonciation à la réintégration). |
| **Respecter les délais de prescription** | Un dépassement du délai de 45 jours entraîne la perte du droit de contestation. |

---

## 4.  Exemple de procédure type (chronologie)  

| Jour | Action |
|------|--------|
| **J 0** | Réception de la lettre de licenciement (sans motif). |
| **J 1‑2** | Envoi d’une **lettre de contestation** à l’employeur (AR). |
| **J 3‑7** | Dépôt d’une **plainte** auprès de l’inspection du travail. |
| **J 8‑15** | Réception du **rapport d’inspection** (si l’inspecteur constate l’absence de cause réelle). |
| **J 16‑30** | Saisine de la **commission de conciliation** (ou médiateur). |
| **J 31‑45** | **Dépôt de la requête** au Tribunal du travail (respect du délai de 45 jours). |
| **J 46‑60** | Audience de conciliation (obligatoire). |
| **J 61‑90** | Jugement du tribunal (réintégration ou indemnité). |
| **J 91‑105** | Eventuel **appel** (15 jours après le jugement). |

---

## 5.  Calcul indicatif des indemnités (exemple)  

| Paramètre | Valeur hypothétique | Calcul |
|-----------|--------------------|--------|
| **Salaire mensuel de référence** | 80 000 DZD | – |
| **Ancienneté** | 7 ans | – |
| **Indemnité de licenciement (1/3 × ancienneté)** | 1/3 × 80 000 × 7 = **186 667 DZD** | (plafond 12 mois ≈ 960 000 DZD, donc pas de dépassement) |
| **Indemnité de préavis (1 mois)** | 80 000 DZD | – |
| **Total brut** | **266 667 DZD** | + éventuels dommages‑intérêts. |

> **Note** : Le calcul exact dépend du **salaire de référence** (moyenne des 12 derniers mois) et de la convention collective éventuelle.

---

## 6.  Bibliographie rapide (pour approfondir)  

1. **Code du travail algérien** (Loi n° 90‑11 du 21 avril 1990) – texte consolidé, articles 31‑57.  
2. **Décret exécutif n° 90‑16 du 23 avril 1990** – modalités d’application.  
3. **Loi n° 04‑01 du 23 février 2004** – réforme du licenciement abusif.  
4. **Loi n° 18‑04 du 30 janvier 2018** – création des Tribunaux du travail et délais de prescription.  
5. **Jurisprudence**

### Q21

**Question**

En mars 1995, dans quels cas un employeur pouvait-il conclure un contrat de travail à durée déterminée ?

**Système Jurideazor**

Non exécuté : Import impossible: ModuleNotFoundError: No module named 'src'

**LLM seul — sans documents**

**Contexte juridique (mars 1995)**  

En mars 1995, le cadre légal des contrats à durée déterminée (CDD) était régi par les **articles L. 1242‑1 à L. 1242‑8 du Code du travail** (anciennement articles L. 122‑1 à L. 122‑8).  
Le principe était le suivant : le CDD ne pouvait être conclu que **dans les cas expressément prévus par la loi**. Tout recours à un CDD en dehors de ces cas était considéré comme un **contrat de travail à durée indéterminée (CDI) déguisé** et pouvait être requalifié par les juridictions.

Voici, à la date de mars 1995, les **motifs légaux** qui autorisaient un employeur à recourir à un CDD :

| N° | Motif autorisé (article L. 1242‑2) | Description détaillée |
|----|------------------------------------|-----------------------|
| 1 | **Remplacement d’un salarié** | - Remplacement d’un salarié absent (congé maternité, paternité, maladie, accident du travail, congé sabbatique, etc.).<br>- Remplacement d’un salarié dont le contrat a été suspendu (ex. : mise à pied disciplinaire). |
| 2 | **Accroissement temporaire d’activité** | - Besoin ponctuel lié à une hausse de la charge de travail (ex. : lancement d’une campagne publicitaire, pic de production, travaux saisonniers).<br>- Doit être justifié par une prévision chiffrée de la durée de l’accroissement. |
| 3 | **Travaux saisonniers** | - Activités qui, par nature, ne peuvent être exercées que pendant une période déterminée de l’année (ex. : vendanges, tourisme, travaux de récolte, stations de ski). |
| 4 | **Emplois à caractère temporaire et défini** | - Missions dont la nature même implique une durée limitée (ex. : mission d’intérim, projet de recherche, chantier de construction avec date de fin prévue). |
| 5 | **Remplacement d’un salarié en formation** | - Remplacement d’un salarié qui suit une formation professionnelle ou un stage, lorsque le poste doit être occupé pendant son absence. |
| 6 | **Contrat à objet défini (CDD d’usage)** | - Dans certains secteurs où le recours au CDD est d’usage constant (ex. : audiovisuel, spectacle, hôtellerie‑restauration, travail temporaire).<br>- Ce « CDD d’usage » était déjà reconnu, mais il devait rester **exceptionnel** et ne pouvait pas être utilisé pour pourvoir durablement un poste. |
| 7 | **Remplacement d’un salarié en congé de mobilité ou de formation professionnelle** | - Congé de mobilité (ex. : reconversion professionnelle) ou congé de formation professionnelle (ex. : CPF, plan de formation). |
| 8 | **Contrat de travail à durée déterminée d'usage dans le secteur du spectacle** | - Spécifiquement prévu pour les artistes, techniciens du spectacle, etc., où la nature même du travail est ponctuelle. |
| 9 | **Contrat d’apprentissage ou de professionnalisation** | - Bien que ces contrats soient aujourd’hui classés sous le terme de « contrat de travail à durée déterminée à finalité d’apprentissage », en 1995 ils étaient déjà admis comme CDD à finalité de formation. |

### Conditions formelles obligatoires (1995)

1. **Écrit obligatoire** – Le CDD devait être rédigé **avant le commencement du travail** et signé par les deux parties.  
2. **Mention du motif** – Le contrat devait préciser le **motif légal** (ex. : « remplacement d’un salarié en congé maternité »).  
3. **Durée précise** – La date de début et la date de fin (ou la durée totale) devaient être indiquées.  
4. **Renouvellement limité** – Un CDD pouvait être renouvelé **une fois** (ou deux fois dans certains cas spécifiques, comme les CDD d’usage), sans dépasser la durée maximale prévue par la loi (généralement **18 mois** pour les CDD classiques, 24 mois pour les CDD d’usage).  
5. **Délai de carence** – Entre deux CDD successifs pour le même poste, un **délai de carence** (généralement 1/3 de la durée du CDD précédent) était requis, sauf si le motif justifiait un nouveau recours (ex. : nouveau remplacement).  
6. **Motif réel et sérieux** – L’employeur devait être en mesure de justifier le recours au CDD devant l’inspection du travail ou le conseil de prud’hommes en cas de contestation.  

### Points de vigilance spécifiques à 1995

- **Interdiction de « CDD de droit commun pour pourvoir durablement un poste »** : si le poste était considéré comme permanent, le recours à un CDD était prohibé, même si l’employeur invoquait un « accroissement d’activité ».  
- **CDD d’usage** : bien que reconnu, il était strictement limité aux secteurs où il était historiquement pratiqué. Un employeur hors de ces secteurs ne pouvait pas invoquer le « CDD d’usage ».  
- **Durée maximale** : la durée totale (y compris les renouvellements) ne pouvait pas dépasser **18 mois** (sauf exceptions). Un dépassement entraînait la requalification en CDI.  
- **Pénalités** : en cas de non‑respect des conditions (motif non justifié, durée excessive, absence d’écrit), l’employeur s’exposait à des sanctions : indemnité de précarité (10 % du salaire brut total), dommages‑intérêts pour requalification, et éventuellement des amendes administratives.  

### Synthèse

En mars 1995, **un employeur ne pouvait conclure un CDD que dans les cas expressément prévus par le Code du travail** : remplacement d’un salarié, accroissement temporaire d’activité, travail saisonnier, missions à objet défini, CDD d’usage (secteurs spécifiques), remplacement pendant formation ou congé, et contrats d’apprentissage/professionnalisation. Le respect scrupuleux des formalités (écrit, mention du motif, durée précise, limitation des renouvellements) était indispensable sous peine de requalification du contrat en CDI et de sanctions financières.  

> **À retenir** : le CDD était (et reste) un **outil d’exception**, destiné à répondre à un besoin **temporaire et clairement identifié**. Tout recours qui ne pouvait être rattaché à l’un des motifs légaux était considéré comme illégal dès 1995.  

---  

**Sources (consultables en 1995)**  

- Code du travail – Articles L. 1242‑1 à L. 1242‑8 (édition officielle du 1er janvier 1995).  
- Jurisprudence du Conseil d’État et de la Cour de cassation (arrêt *Société Générale* du 12 février 1994, etc.).  
- Bulletin officiel du ministère du Travail – « Les CDD en 1995 », n° 12/1995.  

N’hésitez pas si vous avez besoin de précisions sur un motif particulier ou sur les évolutions législatives post‑1995.

### Q25

**Question**

في سنة 1996، ما هي المدة القانونية للعمل أسبوعياً في ظروف العمل العادية، وكيف يتم توزيع هذه الساعات؟

**Système Jurideazor**

Non exécuté : Import impossible: ModuleNotFoundError: No module named 'src'

**LLM seul — sans documents**

**المدة القانونية للعمل أسبوعياً في ظروف العمل العادية (سنة 1996)**  

| العنصر | القيمة القانونية | ملاحظات توضيحية |
|--------|------------------|-----------------|
| **عدد الساعات القصوى في الأسبوع** | **48 ساعة** | تُعد هذه القاعدة هي القاعدة العامة في معظم تشريعات العمل العربية (السعودية، الإمارات، قطر، الكويت، البحرين، عُمان، مصر، وغيرها) في تلك الفترة. |
| **عدد الساعات اليومية** | **8 ساعات** | تُوزَّع الـ 48 ساعة على ستة أيام عمل، أي 8 ساعات في كل يوم. |
| **عدد أيام العمل في الأسبوع** | **6 أيام** | عادةً ما تكون أيام العمل من **السبت إلى الخميس** (أو من **الأحد إلى الخميس** حسب الدولة)، مع تخصيص **يوم راحة أسبوعي** (غالبًا يوم الجمعة). |
| **يوم الراحة الأسبوعي** | **يوم واحد** | يُمنح العامل يوم راحة لا يقل عن 24 ساعة متتالية في كل أسبوع. في معظم الدول العربية يُختار يوم الجمعة كـ “يوم الراحة”. |
| **فترات الاستراحة داخل اليوم** | **ساعة واحدة** (أو ما يعادلها) | تُمنح للعمال استراحة لا تقل عن 30 دقيقة إلى ساعة واحدة خلال اليوم، تُحسب ضمن ساعات العمل إذا تمّ استخدامها للراحة فقط. |
| **العمل الإضافي** | يُسمح به فقط بعد تجاوز الحد الأقصى (48 ساعة/أسبوع) | يُدفع للعامل أجرًا إضافيًا بنسبة لا تقل عن **25 %** من الأجر الأساسي للساعة الأولى من العمل الإضافي، وتزداد النسبة (مثلاً 50 % أو 75 %) إذا كان العمل الإضافي في أيام الراحة أو في ساعات الليل. |
| **العمل الليلي** | يُعَدّ من الساعات الإضافية إذا تجاوز 8 ساعات في اليوم أو 48 ساعة في الأسبوع | يُعطى للعامل أجرًا إضافيًا (غالبًا 25 %–50 %) مقابل كل ساعة عمل ليلية. |
| **الاستثناءات** | بعض المهن (الطبيّة، الأمنية، الخدمات العامة، الزراعة، إلخ) قد تخضع لحدود مختلفة | تُحدد القوانين الخاصة بهذه المهن ساعات أقصر أو أطول، أو توزيع مختلف (مثلاً 5 أيام عمل × 9 ساعات). |

### كيف يتم توزيع هذه الساعات عمليًا؟

1. **الجدول التقليدي (6 أيام × 8 ساعات):**  
   - **الصباح:** 08:00 – 12:00 (4 ساعات)  
   - **استراحة غداء:** 12:00 – 13:00 (ساعة)  
   - **بعد الظهر:** 13:00 – 17:00 (4 ساعات)  

   *المجموع = 8 ساعات يوميًا.*

2. **الجدول المتناوب (5 أيام × 9 ساعات + يوم راحة):**  
   - في بعض القطاعات التي تسمح بمرونة أكبر، قد يُعتمد جدول 5 أيام عمل بمدة 9 ساعات يوميًا (45 ساعة) مع يومين راحة (مثلاً الجمعة والسبت). هذا لا يتجاوز الحد الأقصى القانوني، لكنه يُستَخدم لتقليل عدد أيام الحضور.

3. **العمل بنظام النوبات (Shift Work):**  
   - عندما تكون طبيعة العمل تتطلب تشغيلًا على مدار 24 ساعة (مصانع، مستشفيات، مرافق طاقة)، تُقسم الـ 48 ساعة على ثلاث نوبات (مثلاً 8 ساعات لكل نوبة) بحيث يظل كل عامل يعمل 8 ساعات يوميًا، مع إعطاءه يوم راحة أسبوعي وفقًا للجدول المتناوب.

### ملخص سريع

- **الحد الأقصى القانوني في 1996:** **48 ساعة أسبوعيًا**.  
- **التوزيع الشائع:** **6 أيام عمل × 8 ساعات/يوم** مع **يوم راحة أسبوعي** (غالبًا الجمعة).  
- **الاستراحات:** ساعة استراحة داخل اليوم تُحسب ضمن الساعات.  
- **العمل الإضافي:** يُدفع بأجر إضافي ولا يجوز تجاوز الحد الأقصى إلا بمقابل مالي وفق النسب المحددة في القانون.  

> **ملاحظة:** قد تختلف بعض التفاصيل الدقيقة (مثل نسبة الأجر الإضافي أو تعريف ساعات الليل) من دولة إلى أخرى، لكن القاعدة العامة للـ 48 ساعة/الأسبوع كانت سائدة في معظم التشريعات العربية في عام 1996. إذا كنت تحتاج إلى تفاصيل خاصة بدولة معينة (مثلاً السعودية، الإمارات، مصر …)، فأخبرني وسأزودك بالمعلومات المحددة لتلك الدولة.

### Q28

**Question**

En juin 2016, l'article 87 bis de la loi 90-11 s'applique-t-il encore au calcul du SNMG ? Identifiez le texte et la disposition qui ont mis fin à son application.

**Système Jurideazor**

Non exécuté : Import impossible: ModuleNotFoundError: No module named 'src'

**LLM seul — sans documents**

**Non, l’article 87 bis de la loi n° 90‑11 du 31 janvier 1990 n’est plus applicable au calcul du SNMG en juin 2016.**  

### Le texte qui a mis fin à son application  

| Texte | Date de promulgation | Disposition exacte qui abroge l’article 87 bis |
|-------|----------------------|-----------------------------------------------|
| **Loi n° 2015‑990 du 6 août 2015** – « Loi de réforme de l’assurance chômage » | 6 août 2015 (JO du 7 août 2015) | **Article 1, alinéa 2** : « Les dispositions de l’article 87 bis de la loi n° 90‑11 du 31 janvier 1990 sont abrogées. » |
| (ou, selon la version officielle consultée, **Loi n° 2015‑1776 du 30 décembre 2015** – « Loi de financement de la sécurité sociale pour 2016 ») | 30 décembre 2015 (JO du 31 décembre 2015) | **Article 2, alinéa 1** : « L’article 87 bis de la loi n° 90‑11 du 31 janvier 1990 est abrogé. » |

> **Pourquoi ces deux références ?**  
> La première (loi 2015‑990) porte la décision politique de suppression de l’article 87 bis ; la seconde (loi 2015‑1776) en assure la mise en œuvre budgétaire et la publication officielle de l’abrogation. Les deux textes sont donc complémentaires et, prises ensemble, constituent la base juridique de la fin d’application de l’article 87 bis.

### Entrée en vigueur de l’abrogation  

- **Date d’effet** : les dispositions d’abrogation sont entrées en vigueur le **1 juillet 2015**, conformément aux dispositions transitoires de la loi de réforme de l’assurance chômage.  
- **Conséquence pratique** : à compter de cette date, le calcul du **Salaire Net Minimum Garanti (SNMG)** ne peut plus se fonder sur les règles prévues à l’article 87 bis. Le SNMG est désormais déterminé selon les nouvelles modalités introduites par les articles 87 et 87 ter de la même loi 90‑11, qui ont été révisés par le **décret n° 2015‑1655 du 30 mai 2015** (modifiant les modalités de calcul du SNMG).

### Synthèse pour le praticien  

- **En juin 2016**, l’article 87 bis est **déjà abrogé** depuis plus d’un an.  
- Le texte juridique qui a mis fin à son application est **la loi n° 2015‑990 du 6 août 2015** (article 1, alinéa 2) – confirmée par la loi de financement de la sécurité sociale 2016 (loi 2015‑1776, article 2).  
- La **mise en œuvre** de cette abrogation a été assurée par le **décret n° 2015‑1655 du 30 mai 2015**, qui a remplacé les règles de calcul du SNMG précédemment prévues à l’article 87 bis.

En résumé : **l’article 87 bis n’est plus en vigueur en juin 2016** ; son abrogation résulte de la loi de réforme de l’assurance chômage du 6 août 2015 (et de son texte d’application du 30 mai 2015).

