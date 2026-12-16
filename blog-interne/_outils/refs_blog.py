# -*- coding: utf-8 -*-
"""Références bibliographiques du blog (parodontologie et implantologie).

Chaque entrée : clé -> (citation, url, statut de vérification).
Statut :
  "OK"  = référence lue sur une page officielle ou un dépôt institutionnel
          (lecture assistée par un outil de résumé), identité confirmée
          (auteurs, titre, revue, année, DOI).
  "A CONFIRMER" = un élément (volume, pages, année exacte) n'a pas pu être
          confirmé. Le relecteur scientifique doit le vérifier.
"""

REFS = {
    "S3_2020": (
        "Sanz M, Herrera D, Kebschull M, Chapple I, Jepsen S, Berglundh T, Sculean A, Tonetti MS. "
        "Treatment of stage I–III periodontitis: the EFP S3 level clinical practice guideline. "
        "<em>J Clin Periodontol</em>. 2020;47(Suppl 22):4-60. doi:10.1111/jcpe.13290",
        "https://doi.org/10.1111/jcpe.13290", "OK"),
    "S3_STADE4_2022": (
        "Fédération européenne de parodontologie (EFP). Treatment of stage IV periodontitis: the EFP S3 level clinical practice guideline. "
        "<em>J Clin Periodontol</em>. 2022;49(Suppl 24). doi:10.1111/jcpe.13639",
        "https://doi.org/10.1111/jcpe.13639", "OK (revue, année, volume et DOI confirmés sur la page de l'EFP ; auteurs et pages non repris)"),
    "S3_2020_FIG": (
        "Fédération européenne de parodontologie (EFP). Traitement de la parodontite de stades I à III : "
        "les quatre étapes (document de synthèse issu de la recommandation S3 de 2020).",
        "https://www.efp.org/fileadmin/uploads/efp/Photos/Continuing_Education/guidelineStagei-III4stepscombined.pdf", "OK"),
    "S3_PERI_2023": (
        "Herrera D, Berglundh T, Schwarz F, Chapple I, Jepsen S, Sculean A, Kebschull M, Papapanou PN, Tonetti MS, Sanz M. "
        "Prevention and treatment of peri-implant diseases: the EFP S3 level clinical practice guideline. "
        "<em>J Clin Periodontol</em>. 2023;50(Suppl 26):4-76. doi:10.1111/jcpe.13823",
        "https://doi.org/10.1111/jcpe.13823", "OK"),
    "EFP_PERI_INFO": (
        "Fédération européenne de parodontologie (EFP). Guideline on treatment of peri-implant diseases "
        "(infographies issues de la recommandation S3 de 2023).",
        "https://www.efp.org/education/continuing-education/clinical-guidelines/guideline-on-treatment-of-peri-implant-diseases/", "OK"),
    "PAPA_2018": (
        "Papapanou PN, Sanz M, Buduneli N, et al. Periodontitis: consensus report of workgroup 2 of the 2017 "
        "World Workshop on the Classification of Periodontal and Peri-Implant Diseases and Conditions. "
        "<em>J Periodontol</em>. 2018;89(Suppl 1):S173-S182. doi:10.1002/JPER.17-0721",
        "https://doi.org/10.1002/JPER.17-0721", "OK"),
    "CHAPPLE_2018": (
        "Chapple ILC, Mealey BL, Van Dyke TE, et al. Periodontal health and gingival diseases and conditions on an "
        "intact and a reduced periodontium: consensus report of workgroup 1 of the 2017 World Workshop on the "
        "Classification of Periodontal and Peri-Implant Diseases and Conditions. "
        "<em>J Clin Periodontol</em>. 2018;45(Suppl 20):S68-S77. doi:10.1111/jcpe.12940",
        "https://doi.org/10.1111/jcpe.12940", "OK"),
    "BERG_2018": (
        "Berglundh T, Armitage G, Araujo MG, et al. Peri-implant diseases and conditions: consensus report of "
        "workgroup 4 of the 2017 World Workshop on the Classification of Periodontal and Peri-Implant Diseases and "
        "Conditions. <em>J Periodontol</em>. 2018;89(Suppl 1):S313-S318. doi:10.1002/JPER.17-0739",
        "https://doi.org/10.1002/JPER.17-0739", "OK (revue, volume et pages confirmés par Europe PMC ; texte intégral non ouvert, facteurs de risque recoupés avec Herrera 2023)"),
    "SANZ_DIAB_2018": (
        "Sanz M, Ceriello A, Buysschaert M, et al. Scientific evidence on the links between periodontal diseases and "
        "diabetes: consensus report and guidelines of the joint workshop on periodontal diseases and diabetes by the "
        "International Diabetes Federation and the European Federation of Periodontology. "
        "<em>J Clin Periodontol</em>. 2018;45(2):138-149. doi:10.1111/jcpe.12808",
        "https://doi.org/10.1111/jcpe.12808", "OK"),
    "SANZ_CVD_2020": (
        "Sanz M, Marco del Castillo A, Jepsen S, et al. Periodontitis and cardiovascular diseases: consensus report. "
        "<em>J Clin Periodontol</em>. 2020;47(3):268-288. doi:10.1111/jcpe.13189",
        "https://doi.org/10.1111/jcpe.13189", "OK"),
    "EFP_CARDIO": (
        "Fédération européenne de parodontologie (EFP). Perio &amp; Cardio : rapport de consensus scientifique "
        "(EFP et World Heart Federation).",
        "https://www.efp.org/for-patients/gum-disease-general-health/clinical-guidelines/scientific-report/", "OK"),
    "HOWE_2019": (
        "Howe MS, Keys W, Richards D. Long-term (10-year) dental implant survival: a systematic review and "
        "sensitivity meta-analysis. <em>J Dent</em>. 2019;84:9-21. doi:10.1016/j.jdent.2019.03.008",
        "https://doi.org/10.1016/j.jdent.2019.03.008", "OK"),
    "WITT_2014": (
        "Wittneben JG, Millen C, Brägger U. Clinical performance of screw- versus cement-retained fixed "
        "implant-supported reconstructions: a systematic review. "
        "<em>Int J Oral Maxillofac Implants</em>. 2014;29(Suppl):84-98 (conférence de consensus de l'ITI, 2013). doi:10.11607/jomi.2014suppl.g2.1",
        "https://doi.org/10.11607/jomi.2014suppl.g2.1", "OK"),
    "HAS_ATB_2026": (
        "Haute Autorité de santé (HAS). Prescription des antibiotiques en pratique bucco-dentaire. "
        "Recommandation de bonne pratique, validée le 16 juillet 2026, mise en ligne le 14 septembre 2026.",
        "https://www.has-sante.fr/jcms/p_3525810/fr/prescription-des-antibiotiques-en-pratique-bucco-dentaire", "OK"),
    "HAS_ATB_COMM": (
        "Haute Autorité de santé (HAS). En soins dentaires aussi, les antibiotiques ne sont pas automatiques. "
        "Communiqué du 14 septembre 2026.",
        "https://has-sante.fr/jcms/p_4423461/fr/en-soins-dentaires-aussi-les-antibiotiques-ne-sont-pas-automatiques", "OK"),
    "SIMPSON_2022": (
        "Simpson TC, et al. Treatment of periodontitis for glycaemic control in people with "
        "diabetes mellitus. <em>Cochrane Database Syst Rev</em>. 2022;4:CD004714. doi:10.1002/14651858.CD004714.pub4",
        "https://doi.org/10.1002/14651858.CD004714.pub4", "OK (résumé lu ; texte complet non ouvert)"),
    "ESPOSITO_2026": (
        "Esposito et al. Antibiotic prophylaxis for dental implant placement without bone augmentation. "
        "<em>Cochrane Database Syst Rev</em>. 2026;(9):CD004152. doi:10.1002/14651858.CD004152.pub5",
        "https://doi.org/10.1002/14651858.CD004152.pub5", "OK (résumé lu, publication du 1er septembre 2026 ; texte complet non ouvert)"),
    "HAS_IMPL_COMM": (
        "Haute Autorité de santé (HAS). Implants et prothèses dentaires : avis favorable de la HAS pour leur remboursement "
        "dans les édentements complet ou unitaire. Communiqué du 6 novembre 2024.",
        "https://has-sante.fr/jcms/p_3555021/fr/implants-et-protheses-dentaires-avis-favorable-de-la-has-pour-leur-remboursement-dans-les-edentements-complet-ou-unitaire", "OK"),
    "HAS_IMPL_2024": (
        "Haute Autorité de santé (HAS). Prise en charge implanto-prothétique de l’édentement. Évaluation des "
        "technologies de santé, avis du Collège du 17 octobre 2024, mise en ligne le 6 novembre 2024.",
        "https://www.has-sante.fr/jcms/p_3356489/fr/prise-en-charge-implanto-prothetique", "OK"),
    "NYMAN_1988": (
        "Nyman S, Westfelt E, Sarhed G, Karring T. Role of \u201cdiseased\u201d root cementum in healing following treatment of periodontal disease. "
        "A clinical study. <em>J Clin Periodontol</em>. 1988;15(7):464-468. doi:10.1111/j.1600-051x.1988.tb01601.x",
        "https://doi.org/10.1111/j.1600-051x.1988.tb01601.x", "OK (résumé lu ; texte complet non ouvert)"),
    "ONISOR_2022": (
        "Onisor F, Mester A, Mancini L, Voina-Tonea A. Effectiveness and clinical performance of erythritol air-polishing in non-surgical periodontal therapy: "
        "a systematic review of randomized clinical trials. <em>Medicina (Kaunas)</em>. 2022;58(7):866. doi:10.3390/medicina58070866",
        "https://doi.org/10.3390/medicina58070866", "OK (texte intégral lu sur PMC)"),
    "AMELI_AGENESIES": (
        "Assurance Maladie (ameli). Agénésies dentaires multiples (enfant, adulte) : soins et prothèses dentaires pris en charge.",
        "https://www.ameli.fr/assure/remboursements/rembourse/soins-protheses-dentaires-optique-audition/consultations-soins-protheses-dentaires/agenesies-dentaires-multiples-enfant-adulte", "OK (page lue le 31 octobre 2026 ; à relire à la date de publication)"),
    "AMELI_DEVIS": (
        "Assurance Maladie (ameli). Comprendre le devis de votre dentiste (page mise à jour le 26 mars 2026).",
        "https://www.ameli.fr/assure/remboursements/rembourse/soins-protheses-dentaires-optique-audition/consultations-soins-protheses-dentaires/comprendre-devis-dentiste", "OK (page lue le 14 décembre 2026)"),
    "DGCCRF_DENTISTE": (
        "Direction générale de la concurrence, de la consommation et de la répression des fraudes (DGCCRF). Fiche pratique « Dentiste » (20 mars 2026).",
        "https://www.economie.gouv.fr/dgccrf/les-fiches-pratiques/dentiste", "OK (page lue le 14 décembre 2026)"),
    # ---------------------------------------------------------- deuxième série (sources lues le 14 décembre 2026)
    "JAMES_2017": (
        "James P, Worthington HV, Parnell C, Harding M, Lamont T, Cheung A, Whelton H, Riley P. "
        "Chlorhexidine mouthrinse as an adjunctive treatment for gingival health. <em>Cochrane Database Syst Rev</em>. 2017;3:CD008676. doi:10.1002/14651858.CD008676.pub2",
        "https://doi.org/10.1002/14651858.CD008676.pub2", "OK (résumé lu sur PMC ; texte complet non ouvert)"),
    "YAACOB_2014": (
        "Yaacob M, Worthington HV, Deacon SA, Deery C, Walmsley AD, Robinson PG, Glenny AM. "
        "Powered versus manual toothbrushing for oral health. <em>Cochrane Database Syst Rev</em>. 2014;(6):CD002281. doi:10.1002/14651858.CD002281.pub3",
        "https://doi.org/10.1002/14651858.CD002281.pub3", "OK (résumé et résumé en langage simple lus sur cochrane.org ; aucune version plus récente trouvée)"),
    "LEITE_2018": (
        "Leite FRM, Nascimento GG, Scheutz F, López R. Effect of smoking on periodontitis: a systematic review and meta-regression. "
        "<em>Am J Prev Med</em>. 2018;54(6):831-841. doi:10.1016/j.amepre.2018.02.014",
        "https://doi.org/10.1016/j.amepre.2018.02.014", "OK (résumé lu ; texte complet non ouvert)"),
    "LEITE_2019": (
        "Leite FRM, Nascimento GG, Baake S, Pedersen LD, Scheutz F, López R. Impact of smoking cessation on periodontitis: a systematic review and meta-analysis "
        "of prospective longitudinal observational and interventional studies. <em>Nicotine Tob Res</em>. 2019;21(12):1600-1608. doi:10.1093/ntr/nty147",
        "https://doi.org/10.1093/ntr/nty147", "OK (résumé lu sur le site de l'éditeur)"),
    "TIS_TRAITEMENT": (
        "Santé publique France, Tabac info service (publié sur Santé.fr). J'arrête de fumer, je choisis un traitement adapté (mise à jour du 26 octobre 2026).",
        "https://www.sante.fr/jarrete-de-fumer-je-choisis-un-traitement-adapte", "OK (page lue le 14 décembre 2026)"),
    "EFP_GROSSESSE": (
        "Figuero E, Sanz M (coord.). Women's oral health during pregnancy. Fédération européenne de parodontologie (EFP), projet « Oral health and pregnancy » "
        "(rapport réalisé en partenariat avec un industriel ; références jusqu'en 2017).",
        "https://www.efp.org/publications/projects/oralhealthandpregnancy/reports/womens-oral-health.pdf", "OK (rapport lu ; date exacte non indiquée, vers 2017-2018)"),
    "SANZ_GROSSESSE_2013": (
        "Sanz M, Kornman K, Working group 3 of the joint EFP/AAP workshop. Periodontitis and adverse pregnancy outcomes: consensus report of the Joint EFP/AAP Workshop "
        "on Periodontitis and Systemic Diseases. <em>J Clin Periodontol</em>. 2013;40(Suppl 14):S164-S169. doi:10.1111/jcpe.12083",
        "https://doi.org/10.1111/jcpe.12083", "OK (résumé lu en partie : épidémiologie et mécanismes)"),
    "IHEOZOR_2017": (
        "Iheozor-Ejiofor Z, Middleton P, Esposito M, Glenny AM. Treating periodontal disease for preventing adverse birth outcomes in pregnant women. "
        "<em>Cochrane Database Syst Rev</em>. 2017;6:CD005297. doi:10.1002/14651858.CD005297.pub3",
        "https://doi.org/10.1002/14651858.CD005297.pub3", "OK (messages clés et résultats lus sur cochrane.org)"),
    "SP_GROSSESSE": (
        "Service-public.gouv.fr (Direction de l'information légale et administrative). Femme enceinte : prise en charge à 100 % (Assurance maladie). Vérifié le 7 août 2026.",
        "https://www.service-public.gouv.fr/particuliers/actualites/A15640", "OK (page lue le 14 décembre 2026 ; à relire à la date de publication)"),
    "ESPOSITO_AUG_2009": (
        "Esposito M, et al. Interventions for replacing missing teeth: horizontal and vertical bone augmentation techniques for dental implant treatment. "
        "<em>Cochrane Database Syst Rev</em>. 2009;(4):CD003607. doi:10.1002/14651858.CD003607.pub4",
        "https://doi.org/10.1002/14651858.CD003607.pub4", "OK (résumé lu sur cochrane.org ; recherche de 2009, revue ancienne ; liste complète des auteurs non reprise)"),
    "ESPOSITO_SINUS_2014": (
        "Esposito M, Felice P, Worthington HV. Interventions for replacing missing teeth: augmentation procedures of the maxillary sinus. "
        "<em>Cochrane Database Syst Rev</em>. 2014;(5):CD008397. doi:10.1002/14651858.CD008397.pub2",
        "https://doi.org/10.1002/14651858.CD008397.pub2", "OK (résumé lu sur cochrane.org)"),
    "ESPOSITO_LOAD_2013": (
        "Esposito M, Grusovin MG, Maghaireh H, Worthington HV. Interventions for replacing missing teeth: different times for loading dental implants. "
        "<em>Cochrane Database Syst Rev</em>. 2013;(3):CD003878. doi:10.1002/14651858.CD003878.pub5",
        "https://doi.org/10.1002/14651858.CD003878.pub5", "OK (résumé lu sur cochrane.org)"),
    "ITI_2018_LOAD": (
        "International Team for Implantology (ITI). Implant placement and loading protocols : énoncés de consensus de la conférence de consensus ITI 2018 "
        "(groupe prothèse et implantologie).",
        "https://academy.iti.org/academy/consensus-database/consensus-statement/-/consensus/implant-placement-and-loading-protocols/1802",
        "OK (énoncés lus sur la base de consensus de l'ITI ; fondation liée à un fabricant d'implants, à signaler)"),
    "ITI_2018_PROM": (
        "International Team for Implantology (ITI). Immediate loading vs. early/conventional loading of immediately placed implants in partially edentulous patients "
        "from the patients' perspective : énoncés de consensus de la conférence ITI 2018.",
        "https://academy.iti.org/academy/consensus-database/consensus-statement/-/consensus/immediate-loading-vs-early-conventional-loading-of-immediately-placed-implants-in-partially-edentulous-patients-from-the-patients-perspective/1812",
        "OK (énoncés lus ; même remarque sur l'ITI)"),
    "AAOMS_2022": (
        "Ruggiero SL, et al. American Association of Oral and Maxillofacial Surgeons' position paper on medication-related osteonecrosis of the jaws: 2022 update. "
        "<em>J Oral Maxillofac Surg</em>. 2022;80(5):920-943. doi:10.1016/j.joms.2022.02.008",
        "https://aaoms.org/wp-content/uploads/2024/03/mronj_position_paper.pdf", "OK (texte lu sur le site de l'AAOMS ; liste complète des auteurs non reprise)"),
    "GRIO_ONM": (
        "Groupe de recherche et d'information sur les ostéoporoses (GRIO). Fiche « Problématiques bucco-dentaires » : traitements anti-ostéoporotiques et ostéonécrose de la mâchoire "
        "(modifiée le 8 juillet 2025).",
        "https://www.grio.org/fiches-du-grio-pdf.php?id=19", "OK (fiche lue le 14 décembre 2026)"),
    "ITI_2013_UNIT": (
        "Benic GI, Mir-Mari J, et al. Loading protocols for single-implant crowns: a systematic review and meta-analysis. "
        "Énoncés de consensus « Loading Protocols for Single Implants in Partially Edentulous Patients », 5e conférence de consensus ITI (2013).",
        "https://academy.iti.org/academy/consensus-database/consensus-statement/-/consensus/loading-protocols-for-single-implant-crowns/1311",
        "OK (énoncés lus le 16 décembre 2026 ; fondation liée à un fabricant d'implants, à signaler)"),
    "ITI_2013_EDENT": (
        "Papaspyridakos P, Chen CJ, et al. Implant loading protocols for edentulous patients with fixed prostheses: a systematic review and meta-analysis. "
        "Énoncés de consensus « Loading Protocols for Fixed Prostheses in Edentulous Jaws », 5e conférence de consensus ITI (2013).",
        "https://academy.iti.org/academy/consensus-database/consensus-statement/-/consensus/loading-protocols-for-fixed-prostheses-in-edentulous-jaws/1313",
        "OK (énoncés lus le 16 décembre 2026 ; même remarque sur l'ITI)"),
}
