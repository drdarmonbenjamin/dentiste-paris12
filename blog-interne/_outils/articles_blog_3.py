# -*- coding: utf-8 -*-
"""Articles 14 à 20 (deuxième série, rédigés d'après les sources de refs_blog.py uniquement).

Sources lues le 14 décembre 2026. Ces articles n'ont pas fait l'objet des revues critiques simulées
de la première série : la relecture du Dr Darmon reste l'étape qui fait foi.
"""

ARTICLES_3 = [
# ------------------------------------------------------------------ 14
dict(
slug="bains-de-bouche-quand-sont-ils-utiles",
title="Bains de bouche : quand sont-ils utiles ?",
cat="Gencives",
date="2027-02-08",
lede="Un bain de bouche donne une sensation de fraîcheur, mais que fait-il vraiment pour les gencives ? Les recommandations européennes et une revue Cochrane permettent d'y voir plus clair.",
card="Un complément du brossage dans certains cas, jamais un remplaçant : ce que disent les études.",
key=[
 "Le brossage des dents et le brossage entre les dents restent la base du contrôle de la plaque.",
 "Pour les patients suivis après une parodontite, un bain de bouche antiseptique peut être envisagé dans certains cas, en complément du brossage.",
 "La chlorhexidine réduit nettement la plaque, mais elle colore les dents lorsqu'on l'utilise plusieurs semaines.",
 "La chlorhexidine en bain de bouche est prévue pour une durée limitée, sur conseil du praticien.",
],
sections=[
("base","Le brossage d'abord",
'''<p>Les recommandations européennes de 2020 sur le traitement de la parodontite placent le contrôle de la plaque par le patient au centre de chaque étape. Le brossage des dents, avec une brosse manuelle ou électrique, est le moyen principal de réduire la plaque et l'inflammation des gencives. Le brossage entre les dents s'y ajoute, de préférence avec des brossettes interdentaires lorsque l'espace le permet.</p>
<p>Les bains de bouche et dentifrices antiseptiques sont présentés comme des <strong>compléments</strong> de ce brossage. Ils ne le remplacent pas.</p>'''),
("quand","Dans quels cas un bain de bouche antiseptique peut-il aider ?",
'''<ul class="check-list">
<li><strong>Pendant le traitement d'une parodontite</strong> : un bain de bouche à la chlorhexidine peut être envisagé pour une durée limitée, dans des cas précis, en complément du traitement réalisé au fauteuil. Les recommandations laissent ce choix à l'appréciation du praticien.</li>
<li><strong>Pendant le suivi après une parodontite</strong> : des mesures complémentaires, dont les antiseptiques, peuvent être envisagées dans des cas précis pour contrôler l'inflammation des gencives. Si un bain de bouche est utilisé, les recommandations suggèrent des produits contenant de la chlorhexidine, des huiles essentielles ou du chlorure de cétylpyridinium.</li>
</ul>
<p>Les recommandations soulignent qu'il reste à préciser la durée d'utilisation de ces produits, et que leurs effets indésirables doivent être pris en compte.</p>'''),
("chlorhexidine","La chlorhexidine : ce que montre la revue Cochrane",
'''<p>Une revue Cochrane publiée en 2017 a rassemblé 51 études (5 345 participants) sur la chlorhexidine en bain de bouche, utilisée en plus du brossage pendant au moins quatre semaines.</p>
<ul class="check-list">
<li><strong>Plaque</strong> : la réduction est importante à 4 à 6 semaines et à 6 mois (preuve de qualité élevée).</li>
<li><strong>Inflammation des gencives</strong> : elle diminue aussi, mais d'une quantité que les auteurs ne jugent pas cliniquement importante.</li>
<li><strong>Coloration des dents</strong> : elle augmente nettement après quatre semaines d'utilisation ou plus.</li>
<li><strong>Autres effets rapportés</strong> : modification du goût, effets sur la muqueuse de la bouche, sensation de brûlure.</li>
<li>Aucune concentration de chlorhexidine ne s'est montrée plus efficace qu'une autre.</li>
</ul>'''),
("conseil","En pratique",
'''<p>Un bain de bouche antiseptique se choisit sur conseil du chirurgien-dentiste, pour une situation et une durée données. Un bain de bouche ne remplace ni le brossage, ni l'examen qui permet de comprendre pourquoi des gencives saignent : voir l'article « Gencives qui saignent : comprendre la gingivite ».</p>'''),
],
resume="Le brossage des dents et entre les dents reste la base. Un bain de bouche antiseptique peut compléter ce brossage dans certains cas, sur conseil du praticien : la chlorhexidine réduit nettement la plaque, mais elle colore les dents et s'utilise pour une durée limitée.",
refs=["S3_2020","S3_2020_FIG","JAMES_2017"],
related=["gencives-qui-saignent-la-gingivite","apres-le-traitement-parodontal-la-maintenance","brosse-a-dents-electrique-ou-manuelle"],
claims=[
 ("Brossage manuel ou électrique : moyen principal de réduire plaque et gingivite ; brossage interdentaire, de préférence avec des brossettes ; antiseptiques présentés comme compléments.","S3_2020","R1.1, texte d'accompagnement (texte intégral, PMC)"),
 ("Chlorhexidine en bain de bouche pour une durée limitée, dans des cas précis, en complément du débridement : grade 0 (laissé au praticien) ; coloration et coût mentionnés.","S3_2020","R2.13 (texte intégral, PMC)"),
 ("Suivi : antiseptiques envisageables dans des cas précis (R4.10, R4.11 A, grade 0) ; si utilisés, bains de bouche à la chlorhexidine, aux huiles essentielles ou au chlorure de cétylpyridinium suggérés (R4.13, grade B) ; durée d'utilisation à définir ; effets indésirables à prendre en compte ; coloration seul effet notable dans les études.","S3_2020","R4.10 à R4.13 (texte intégral, PMC)"),
 ("51 études, 5 345 participants ; plaque : réduction importante à 4-6 semaines et 6 mois (qualité élevée) ; gingivite : réduction de 0,21 point d'indice jugée non cliniquement pertinente ; coloration accrue (qualité modérée) ; goût, muqueuse, brûlure ; aucune concentration supérieure.","JAMES_2017","Résumé (PMC6464488)"),
],
),
# ------------------------------------------------------------------ 15
dict(
slug="brosse-a-dents-electrique-ou-manuelle",
title="Brosse à dents électrique ou manuelle : ce que montrent les études",
cat="Gencives",
date="2027-02-22",
lede="La question revient souvent au fauteuil. Une revue Cochrane a comparé les deux types de brosse dans 56 études : voici ce qu'elle mesure, et ce qu'elle ne permet pas de dire.",
card="Un avantage modeste pour la brosse électrique sur la plaque et la gingivite, dont l'intérêt à long terme reste incertain.",
key=[
 "Dans la revue Cochrane, la brosse électrique réduit un peu plus la plaque et l'inflammation des gencives que la brosse manuelle.",
 "L'écart est modeste et la preuve est de qualité modérée ; l'intérêt à long terme pour la santé des dents n'est pas établi.",
 "Les recommandations européennes considèrent les deux types de brosse comme valables.",
 "Quel que soit le type de brosse, le brossage entre les dents reste nécessaire.",
],
sections=[
("etude","Ce qu'a comparé la revue Cochrane",
'''<p>Cette revue, mise à jour en 2014, a retenu 56 essais publiés de 1964 à 2011, dans lesquels 5 068 personnes ont été réparties au hasard entre une brosse électrique et une brosse manuelle, utilisées sans supervision pendant au moins quatre semaines. La recherche des études s'est arrêtée en janvier 2014.</p>'''),
("resultats","Les résultats",
'''<ul class="check-list">
<li><strong>Plaque</strong> : 11 % de réduction supplémentaire avec la brosse électrique après 1 à 3 mois, et 21 % au-delà de 3 mois.</li>
<li><strong>Inflammation des gencives</strong> : 6 % de réduction supplémentaire après 1 à 3 mois, et 11 % au-delà de 3 mois.</li>
<li><strong>Type de brosse</strong> : les brosses à mouvement rotatif oscillant sont les plus étudiées ; elles réduisent la plaque et l'inflammation aux deux échéances.</li>
<li><strong>Effets indésirables</strong> : peu d'études les ont rapportés ; ceux qui l'ont été étaient localisés et temporaires.</li>
</ul>
<p>La qualité de la preuve est jugée modérée. Les auteurs indiquent que l'importance clinique de ces écarts reste incertaine, de même que le bénéfice à long terme pour la santé bucco-dentaire.</p>'''),
("recommandations","Ce que disent les recommandations européennes",
'''<p>Les recommandations européennes de 2020 sur le traitement de la parodontite présentent le brossage, avec une brosse manuelle ou électrique, comme le moyen principal de réduire la plaque et l'inflammation des gencives. Pour les patients suivis après une parodontite, la brosse électrique peut être envisagée comme une alternative à la brosse manuelle : le choix est laissé au praticien et au patient.</p>'''),
("choisir","Comment choisir ?",
'''<p>Le choix de la brosse à dents et des brossettes interdentaires se fait selon les besoins de chacun. Une brosse électrique ne dispense ni d'un brossage soigneux, ni du brossage entre les dents. La méthode se montre en bouche : demandez à votre praticien de vérifier votre geste lors d'un rendez-vous.</p>'''),
],
resume="La revue Cochrane montre un avantage modeste de la brosse électrique sur la plaque et l'inflammation des gencives, avec une preuve de qualité modérée et un intérêt à long terme incertain. Les recommandations européennes considèrent les deux types de brosse comme valables, toujours complétés par le brossage entre les dents.",
refs=["YAACOB_2014","S3_2020","S3_2020_FIG"],
related=["gencives-qui-saignent-la-gingivite","bains-de-bouche-quand-sont-ils-utiles","apres-le-traitement-parodontal-la-maintenance"],
claims=[
 ("56 essais (1964 à 2011), 5 068 participants, brossage non supervisé d'au moins 4 semaines ; recherche jusqu'au 23 janvier 2014 ; mise à jour publiée en 2014.","YAACOB_2014","Résumé en langage simple (page Cochrane)"),
 ("Plaque : -11 % (1 à 3 mois), -21 % (plus de 3 mois) ; gingivite : -6 % et -11 % ; qualité modérée ; brosses rotatives oscillantes les plus étudiées (27 essais) ; effets indésirables localisés et temporaires ; importance clinique et bénéfice à long terme incertains.","YAACOB_2014","Résumé et résumé en langage simple (page Cochrane)"),
 ("Brossage manuel ou électrique recommandé comme moyen principal de contrôle de la plaque et de la gingivite.","S3_2020","R1.1, texte d'accompagnement"),
 ("Soins de soutien : brosse électrique envisageable comme alternative (R4.5, grade 0, cinq essais à haut risque de biais).","S3_2020","R4.5 (texte intégral, PMC)"),
 ("Choix de la brosse et des brossettes selon les besoins du patient.","S3_2020_FIG","Étape 4, hygiène quotidienne"),
],
),
# ------------------------------------------------------------------ 16
dict(
slug="tabac-et-gencives-pourquoi-arreter",
title="Tabac et gencives : pourquoi arrêter change le traitement",
cat="Santé générale",
date="2027-03-08",
lede="Le tabac est un facteur de risque reconnu de la parodontite. Les études disponibles montrent que l'arrêt fait baisser ce risque, et les recommandations font de l'aide à l'arrêt une partie du traitement.",
card="Le tabac augmente le risque de parodontite ; l'arrêt le ramène à celui des non-fumeurs.",
key=[
 "Fumer augmente le risque d'apparition et d'aggravation de la parodontite.",
 "Dans les quelques études disponibles, le risque des anciens fumeurs devient comparable à celui des personnes qui n'ont jamais fumé.",
 "Arrêter de fumer améliore aussi, modestement, les résultats du traitement des gencives.",
 "L'aide à l'arrêt du tabac est recommandée dès le début du traitement de la parodontite et pendant le suivi. Votre chirurgien-dentiste peut vous prescrire des substituts nicotiniques.",
],
sections=[
("risque","Ce que le tabac change pour les gencives",
'''<p>Une revue systématique publiée en 2018 a rassemblé les études qui suivent des personnes dans le temps. En combinant 14 d'entre elles, les auteurs estiment que fumer augmente le risque de parodontite de 85 % (risque relatif de 1,85). Ils concluent que le tabac a un effet défavorable sur l'apparition et sur l'aggravation de la maladie.</p>'''),
("arret","Et quand on arrête ?",
'''<p>Une seconde revue, publiée en 2019 par la même équipe, a étudié l'effet de l'arrêt du tabac à partir de six études :</p>
<ul class="check-list">
<li>le risque de parodontite des <strong>anciens fumeurs</strong> n'est pas différent de celui des personnes qui n'ont jamais fumé ;</li>
<li>celui des <strong>fumeurs</strong> est environ 1,8 fois plus élevé que celui des non-fumeurs ;</li>
<li>chez les patients traités pour une parodontite, ceux qui arrêtent de fumer obtiennent des résultats un peu meilleurs : les poches autour des dents diminuent d'environ 0,3 mm de plus que chez ceux qui continuent.</li>
</ul>
<p>Les auteurs soulignent que ces résultats reposent sur peu d'études, avec un suivi court (un à deux ans), et recommandent d'intégrer l'aide à l'arrêt du tabac au traitement des gencives.</p>'''),
("traitement","Une partie du traitement, pas un conseil en plus",
'''<p>Les recommandations européennes de 2020 recommandent l'aide à l'arrêt du tabac dès la première étape du traitement de la parodontite, puis pendant les soins de soutien. Elles en attendent une amélioration des résultats du traitement et de la stabilité des gencives.</p>
<p>Pour les implants, les données sur le tabac sont moins tranchées que pour la plaque, mais la recommandation européenne de 2023 recommande, là aussi, l'aide à l'arrêt.</p>'''),
("aide","Se faire aider",
'''<ul class="check-list">
<li><strong>Votre chirurgien-dentiste</strong> peut vous prescrire des substituts nicotiniques. Sur ordonnance, ils sont remboursés par l'Assurance maladie.</li>
<li><strong>Tabac info service</strong> propose un accompagnement par téléphone au 39 89, ainsi qu'un site et une application.</li>
</ul>'''),
],
resume="Le tabac augmente le risque de parodontite et nuit aux résultats du traitement. L'arrêt ramène ce risque au niveau de celui des non-fumeurs et améliore les résultats : c'est pourquoi l'aide à l'arrêt fait partie du traitement recommandé, avec des aides concrètes à votre disposition.",
refs=["LEITE_2018","LEITE_2019","S3_2020","S3_PERI_2023","BERG_2018","TIS_TRAITEMENT"],
related=["parodontite-comprendre-la-maladie-des-gencives","traiter-une-parodontite-les-quatre-etapes","peut-on-poser-un-implant-apres-une-parodontite"],
claims=[
 ("28 études incluses, 14 méta-analysées ; le tabac augmente le risque de parodontite de 85 % (RR 1,85 ; IC 95 % 1,5 à 2,2) ; effet défavorable sur l'incidence et la progression.","LEITE_2018","Résumé"),
 ("Six études, suivi de 12 à 24 mois ; anciens fumeurs vs non-fumeurs : RR 0,97 (non significatif) ; fumeurs vs non-fumeurs : RR 1,82 ; l'arrêt réduit le risque d'apparition et de progression ; traitement non chirurgical : réduction supplémentaire de profondeur de poche de 0,32 mm (IC 0,07 à 0,52) chez ceux qui arrêtent ; peu d'études ; interventions d'arrêt à intégrer au traitement.","LEITE_2019","Résumé"),
 ("Aide à l'arrêt du tabac recommandée à l'étape 1 (R1.6, grade A, six études prospectives) et en soins de soutien (R4.18, grade A) ; justification : amélioration des résultats et de la stabilité.","S3_2020","R1.6 et R4.18 (texte intégral, PMC)"),
 ("Implants : données sur le tabac moins tranchées pour la péri-implantite.","BERG_2018","Facteurs de risque"),
 ("Implants : aide à l'arrêt du tabac recommandée (R5.7, grade A, preuve très faible).","S3_PERI_2023","R5.7"),
 ("Substituts nicotiniques remboursés sur ordonnance d'un médecin, infirmier, chirurgien-dentiste, sage-femme ou masseur-kinésithérapeute ; accompagnement au 39 89.","TIS_TRAITEMENT","Page Santé.fr / Tabac info service (mise à jour du 26 octobre 2026)"),
],
),
# ------------------------------------------------------------------ 17
dict(
slug="grossesse-et-gencives",
title="Grossesse et gencives : ce qu'il faut savoir",
cat="Santé générale",
date="2027-03-22",
lede="Pendant la grossesse, les gencives saignent plus facilement chez beaucoup de femmes. Pourquoi, est-ce grave, et peut-on se faire soigner ? Le point sur ce que disent la Fédération européenne de parodontologie et la Cochrane.",
card="Gingivite de grossesse, examen pris en charge, soins possibles : ce que disent les études.",
key=[
 "L'inflammation des gencives est fréquente pendant la grossesse et s'atténue en général dans les mois qui suivent l'accouchement.",
 "Un examen de prévention bucco-dentaire est intégralement pris en charge, du 4e mois de grossesse jusqu'à la fin du 6e mois après l'accouchement.",
 "Les études n'ont pas rapporté d'effet indésirable du traitement des gencives pendant la grossesse.",
 "Traiter les gencives améliore la santé de la bouche, mais il n'est pas démontré que cela réduise le risque de naissance prématurée.",
],
sections=[
("gingivite","La gingivite de grossesse",
'''<p>Selon un rapport de la Fédération européenne de parodontologie, la gingivite de grossesse touche, selon les études récentes, de 38 % à près de 94 % des femmes enceintes. Il s'agit d'une inflammation des gencives liée à la plaque, modifiée par la grossesse : les hormones, notamment la progestérone et les œstrogènes, y jouent un rôle. Elle peut apparaître ou s'aggraver même lorsque la plaque est peu abondante.</p>
<p>L'inflammation augmente au fil de la grossesse, avec un pic le plus souvent au troisième trimestre. Environ trois mois après l'accouchement, elle revient en général au niveau du premier trimestre, sans atteinte durable des tissus qui soutiennent les dents.</p>'''),
("epulis","L'épulis de grossesse",
'''<p>Plus rarement (de 0,2 % à 9,6 % des femmes enceintes selon les études), une petite boule rouge violacée apparaît sur la gencive, le plus souvent entre deux dents. Elle saigne facilement. Elle apparaît en général au deuxième trimestre et grossit jusqu'à l'accouchement. Lorsqu'elle ne gêne ni pour manger ni sur le plan esthétique, elle n'est en général pas retirée pendant la grossesse : elle peut régresser d'elle-même après l'accouchement, et elle peut récidiver si on l'enlève.</p>'''),
("bebe","Gencives et déroulement de la grossesse",
'''<p>Des études ont observé une association entre la parodontite de la mère et certaines complications : naissance prématurée, petit poids de naissance, pré-éclampsie. Selon le consensus européen et américain de 2013, ces associations sont modestes et varient selon les populations étudiées et la façon de mesurer la maladie.</p>
<p>Une revue Cochrane de 2017 a rassemblé 15 essais (7 161 participantes). Comparé à l'absence de traitement, le traitement des gencives pendant la grossesse :</p>
<ul class="check-list">
<li>ne montre pas de différence nette sur les naissances avant 37 semaines (preuve de faible qualité) ;</li>
<li>pourrait réduire les naissances de bébés de moins de 2,5 kg (preuve de faible qualité).</li>
</ul>
<p>Aucune des études qui les ont recherchés n'a rapporté d'effet indésirable du traitement.</p>'''),
("examen","Un examen pris en charge",
'''<p>À partir du 4e mois de grossesse et jusqu'au dernier jour du 6e mois après l'accouchement, vous pouvez bénéficier d'un examen de prévention bucco-dentaire. Il est intégralement pris en charge par l'Assurance maladie, sans avance de frais. Après votre déclaration de grossesse, votre caisse vous envoie une invitation et l'imprimé de prise en charge, à présenter au chirurgien-dentiste.</p>'''),
],
resume="Pendant la grossesse, les gencives s'enflamment facilement sous l'effet des hormones ; cela s'atténue en général après l'accouchement. Un examen de prévention est pris en charge du 4e mois de grossesse à la fin du 6e mois après la naissance. Les études n'ont pas rapporté d'effet indésirable du traitement des gencives pendant la grossesse.",
refs=["EFP_GROSSESSE","SANZ_GROSSESSE_2013","IHEOZOR_2017","SP_GROSSESSE"],
related=["gencives-qui-saignent-la-gingivite","parodontite-comprendre-la-maladie-des-gencives","bains-de-bouche-quand-sont-ils-utiles"],
claims=[
 ("Gingivite de grossesse : prévalence de 38 % à 93,75 % ; rôle des hormones ; peut apparaître avec une plaque faible ; pic le plus souvent au 3e trimestre ; retour aux valeurs du 1er trimestre environ 3 mois après l'accouchement, sans atteinte irréversible.","EFP_GROSSESSE","Sections gingivite de grossesse (rapport réalisé avec le soutien d'un industriel : à signaler au relecteur)"),
 ("Granulome gravidique : 0,2 à 9,6 % ; gencive interproximale ; saigne facilement ; 2e trimestre ; pas d'exérèse sans gêne fonctionnelle ou esthétique (récidive possible, régression spontanée après l'accouchement).","EFP_GROSSESSE","Section granulome gravidique"),
 ("Associations entre parodontite maternelle et petit poids, prématurité, pré-éclampsie : modestes, variables selon les populations et les méthodes.","SANZ_GROSSESSE_2013","Résumé, épidémiologie"),
 ("15 essais, 7 161 participantes ; prématurité < 37 semaines : RR 0,87 (IC 0,70 à 1,10), faible qualité ; petit poids < 2 500 g : RR 0,67 (IC 0,48 à 0,95), faible qualité ; aucun effet indésirable rapporté dans les études qui les ont recherchés.","IHEOZOR_2017","Page Cochrane, messages clés et résultats"),
 ("Examen de prévention bucco-dentaire du 4e mois de grossesse au dernier jour du 6e mois après l'accouchement, intégralement pris en charge sans avance de frais ; invitation et imprimé envoyés après la déclaration de grossesse.","SP_GROSSESSE","Page service-public.gouv.fr (vérifiée le 7 août 2026)"),
],
),
# ------------------------------------------------------------------ 18
dict(
slug="manque-d-os-avant-un-implant-la-greffe-osseuse",
title="Manque d'os avant un implant : à quoi sert une greffe ?",
cat="Implants",
date="2027-02-15",
lede="Pour tenir, un implant doit être entouré d'assez d'os. Lorsque l'os manque, plusieurs solutions existent : augmenter le volume d'os, ou adapter l'implant. Voici ce qu'en disent les revues Cochrane.",
card="Greffe, comblement du sinus ou implant court : ce que comparent les études, et leurs limites.",
key=[
 "Un implant a besoin d'un volume d'os suffisant pour être stable.",
 "Plusieurs techniques permettent d'augmenter ce volume, mais les études ne permettent pas de dire laquelle est la meilleure.",
 "Dans certaines situations, des implants plus courts sont une alternative étudiée, avec moins de complications.",
 "Le choix se discute au cas par cas, selon le volume d'os disponible et votre situation.",
],
sections=[
("pourquoi","Pourquoi l'os peut manquer",
'''<p>Un implant est fixé dans l'os de la mâchoire, et il a besoin d'un volume d'os suffisant pour être stable. Après la perte d'une dent, ce volume peut être insuffisant en largeur ou en hauteur. À l'arrière de la mâchoire du haut, la cavité naturelle du sinus peut aussi limiter la hauteur d'os disponible.</p>
<p>Dans son évaluation de 2024, la HAS mentionne, dans la phase de traitement, d'éventuels aménagements autour de l'implant. Une augmentation du volume d'os peut en faire partie.</p>'''),
("greffe","Augmenter l'os en largeur ou en hauteur",
'''<p>Une revue Cochrane a comparé les techniques d'augmentation osseuse dans 13 essais. Ses conclusions :</p>
<ul class="check-list">
<li>plusieurs techniques permettent d'augmenter l'os en largeur et en hauteur, mais on ne sait pas laquelle est préférable ;</li>
<li>les complications sont fréquentes, surtout pour l'augmentation en hauteur ;</li>
<li>sur une mâchoire du bas résorbée, des implants courts semblent plus efficaces et entraînent moins de complications qu'une greffe en hauteur suivie d'implants classiques ;</li>
<li>certains substituts osseux pourraient causer moins de complications et de douleurs que l'os prélevé sur le patient.</li>
</ul>
<p>Ces conclusions reposent sur peu d'essais et peu de patients, souvent avec un risque de biais élevé. La recherche des études date de 2009 : c'est une revue ancienne, et les techniques ont évolué depuis.</p>'''),
("sinus","Le comblement du sinus",
'''<p>Une seconde revue Cochrane, mise à jour en 2014, a étudié l'élévation du plancher du sinus, aussi appelée comblement du sinus ou « sinus lift », dans 18 essais (650 participants).</p>
<ul class="check-list">
<li>Lorsque la hauteur d'os restante est de 4 à 9 mm, les données ne permettent pas de dire si le comblement du sinus donne de meilleurs ou de moins bons résultats que des implants courts (5 à 8,5 mm).</li>
<li>Les complications sont plus fréquentes avec le comblement du sinus : sinusite, infection, saignement, et, lorsque l'os est prélevé sur le patient, des atteintes liées au site de prélèvement.</li>
<li>Aucune technique de comblement ne s'est montrée supérieure aux autres pour éviter l'échec.</li>
</ul>'''),
("decider","Comment se prend la décision",
'''<p>La solution dépend du volume d'os, de sa localisation et de votre situation. Pour une greffe osseuse ou une élévation du sinus, la HAS recommande une antibioprophylaxie dans la population générale. Avant de décider, il est légitime de demander quelles options existent dans votre cas, avec leurs avantages et leurs risques.</p>'''),
],
resume="Quand l'os manque, il peut être augmenté par une greffe ou un comblement du sinus, ou l'implant peut être adapté, par exemple avec des implants plus courts. Les études ne désignent pas une technique meilleure que les autres et rapportent des complications plus fréquentes après augmentation osseuse : le choix se discute selon votre situation.",
refs=["ESPOSITO_AUG_2009","ESPOSITO_SINUS_2014","HAS_IMPL_2024","HAS_ATB_2026"],
related=["implant-dentaire-le-parcours-evalue-par-la-has","implant-et-dent-le-meme-jour-mise-en-charge-immediate","peut-on-poser-un-implant-apres-une-parodontite"],
claims=[
 ("Phase de traitement : chirurgie de pose avec d'éventuels aménagements autour de l'implant.","HAS_IMPL_2024","Page HAS, parcours de soins"),
 ("13 essais (3 horizontaux, 106 patients ; 10 verticaux, 218 patients) ; techniques nombreuses, aucune préférable ; complications fréquentes surtout en vertical ; implants courts plus efficaces et moins de complications que l'augmentation verticale sur mandibule résorbée (complications : OR 4,97) ; certains substituts avec moins de complications et de douleurs que l'os autogène ; peu d'essais, haut risque de biais ; recherche du 11 juin 2009.","ESPOSITO_AUG_2009","Page Cochrane, résumé et conclusions"),
 ("18 essais, 650 participants ; hauteur résiduelle de 4 à 9 mm : preuve insuffisante pour départager sinus lift et implants courts (5 à 8,5 mm) ; complications plus fréquentes avec sinus lift (OR 4,77) : sinusite, infection, saignement, et troubles liés au prélèvement d'os autogène ; aucune technique supérieure ; recherche du 17 janvier 2014.","ESPOSITO_SINUS_2014","Page Cochrane, résultats et conclusions"),
 ("Greffe osseuse et élévation sinusienne : antibioprophylaxie recommandée en population générale.","HAS_ATB_2026","PDF, tableaux 3 et 13"),
],
),
# ------------------------------------------------------------------ 19
dict(
slug="implant-et-dent-le-meme-jour-mise-en-charge-immediate",
title="Implant et dent le même jour : mise en esthétique ou mise en charge immédiate ?",
cat="Implants",
date="2027-03-01",
lede="Repartir avec une dent fixe le jour de la pose de l'implant recouvre deux situations différentes : la mise en esthétique immédiate, le plus souvent pour une dent unitaire, et la mise en charge immédiate, le plus souvent pour un bridge complet sur plusieurs implants. Ce que disent la Cochrane et les consensus internationaux.",
card="Dent provisoire sans contact ou bridge qui sert à mâcher : deux protocoles différents, à des conditions précises.",
key=[
 "La mise en esthétique immédiate pose dans la semaine une dent provisoire qui ne touche pas les dents opposées : elle concerne surtout la dent unitaire.",
 "La mise en charge immédiate pose dans la semaine une prothèse qui sert à mâcher : elle concerne surtout les bridges complets fixés sur plusieurs implants.",
 "Dans les deux cas, les études rapportent des taux de survie des implants élevés, à condition que les implants soient très stables dès leur pose et que le cas s'y prête.",
 "Ce choix se fait au cas par cas, avec une solution de repli prévue dès le départ.",
],
sections=[
("definitions","Deux protocoles à ne pas confondre",
'''<p>Après la pose d'un implant, l'os cicatrise autour de lui. Le consensus de l'International Team for Implantology (ITI) de 2018 distingue ce que l'on fixe sur l'implant dans la semaine qui suit la pose :</p>
<ul class="check-list">
<li><strong>mise en esthétique immédiate</strong> (restauration immédiate) : une dent provisoire est fixée, mais elle est maintenue hors de contact avec les dents de l'autre mâchoire. Elle rend le sourire, sans servir à mâcher ;</li>
<li><strong>mise en charge immédiate</strong> : la prothèse est en contact avec les dents de l'autre mâchoire. Elle sert à mâcher dès la première semaine : on parle de mise en fonction occlusale.</li>
</ul>
<p>Le même consensus parle de mise en charge précoce entre une semaine et deux mois après la pose, et de mise en charge conventionnelle après plus de deux mois de cicatrisation.</p>
<p>En pratique, la mise en esthétique immédiate concerne surtout le remplacement d'une dent unitaire, notamment à l'avant de la bouche. La mise en charge immédiate concerne surtout la mâchoire entièrement édentée, avec un bridge complet provisoire vissé le jour même sur plusieurs implants.</p>'''),
("esthetique","La mise en esthétique immédiate : la dent unitaire",
'''<p>Pour une dent unitaire, le consensus de l'ITI de 2013 conclut que les données comparatives sont solides pour la mise en charge immédiate comme pour la mise en charge conventionnelle, en ce qui concerne la survie de l'implant et la stabilité de l'os autour de lui. Il pose des conditions : une bonne stabilité de l'implant à la pose, l'absence de contre-indication générale ou locale, et un bénéfice attendu supérieur aux risques.</p>
<p>À l'avant de la bouche, ce consensus juge les données sur la gencive insuffisantes pour recommander ces protocoles dans les situations où l'esthétique est très exigeante : ils doivent y être abordés avec prudence, par des praticiens expérimentés. Pour une molaire du haut, la mise en charge conventionnelle reste le protocole de choix.</p>
<p>Ce consensus ne distingue pas toujours la dent provisoire hors contact de la mise en charge en occlusion. Pour une dent unitaire, la dent provisoire est en pratique le plus souvent maintenue hors contact : c'est la mise en esthétique immédiate.</p>
<p>Lorsque l'implant est posé le jour même de l'extraction et qu'une dent provisoire y est fixée aussitôt, le consensus de 2018 rapporte un taux de survie moyen de 98 %. Il réserve cette option aux situations où elle apporte un avantage au patient, à un praticien expérimenté et à des conditions locales favorables : parois osseuses intactes, paroi osseuse côté lèvre d'au moins 1 mm, gencive épaisse, absence d'infection aiguë, implant stable.</p>'''),
("fonction","La mise en charge immédiate : le bridge complet sur implants",
'''<p>Pour une mâchoire entièrement édentée, le consensus de l'ITI de 2013 estime, avec un niveau de preuve élevé, qu'un bridge provisoire fixe d'un seul tenant, vissé sur plusieurs implants dès la pose, donne des résultats aussi prévisibles qu'une mise en charge précoce ou conventionnelle, à la mâchoire du bas comme à celle du haut. Dans les études, le nombre d'implants variait de 2 à 10 à la mâchoire du bas et de 4 à 12 à la mâchoire du haut.</p>
<p>Ses avantages, selon ce consensus : des dents fixes dès les premiers jours, moins de gêne liée à une prothèse amovible provisoire, et un traitement plus court. Mais ce traitement est complexe et demande une sélection rigoureuse des cas :</p>
<ul class="check-list">
<li>la stabilité de chaque implant doit être vérifiée avant de le mettre en charge ;</li>
<li>une augmentation osseuse ou un comblement du sinus réalisé en même temps est une contre-indication relative ;</li>
<li>le nombre, la taille et la répartition des implants dépendent du projet de prothèse, de la forme de la mâchoire et du volume d'os.</li>
</ul>'''),
("cochrane","Ce que montre la revue Cochrane",
'''<p>Une revue Cochrane de 2013 a retenu 26 essais (1 217 participants, 2 120 implants), qui portent sur des dents unitaires comme sur des mâchoires entières. Entre mise en charge immédiate et conventionnelle, elle ne montre pas de différence nette d'échec de la prothèse ou de l'implant la première année. Les auteurs jugent toutefois la preuve de très faible qualité, appellent à la prudence, et considèrent qu'une forte stabilité de l'implant au moment de la pose est une condition préalable. La recherche des études date de 2012.</p>'''),
("patient","Une solution de repli et le point de vue du patient",
'''<p>Le consensus de l'ITI de 2018 rappelle que des facteurs liés au patient, un manque de stabilité de l'implant à la pose ou la nécessité d'augmenter le volume d'os peuvent empêcher d'obtenir le résultat prévu. Il recommande de prévoir, dès la planification et dans l'information du patient, une solution de repli.</p>
<p>Du point de vue du patient, les quelques études disponibles chez des personnes partiellement édentées ne montrent pas de différence entre une dent provisoire posée immédiatement et une mise en charge conventionnelle : les deux peuvent donner des résultats satisfaisants.</p>'''),
],
resume="Une dent provisoire posée sans contact avec les dents opposées (mise en esthétique immédiate, surtout pour une dent unitaire) et une prothèse qui sert à mâcher dès la première semaine (mise en charge immédiate, surtout pour un bridge complet sur plusieurs implants) sont deux protocoles différents. Les deux donnent de bons résultats dans les études lorsque les conditions sont réunies, notamment des implants stables dès leur pose ; la décision se prend au cas par cas, avec une solution de repli prévue.",
refs=["ITI_2018_LOAD","ITI_2013_UNIT","ITI_2013_EDENT","ESPOSITO_LOAD_2013","ITI_2018_PROM"],
related=["implant-dentaire-le-parcours-evalue-par-la-has","manque-d-os-avant-un-implant-la-greffe-osseuse","prothese-sur-implant-vissee-ou-scellee"],
claims=[
 ("Définitions : restauration immédiate = prothèse hors occlusion dans la semaine ; mise en charge immédiate = prothèse en occlusion dans la semaine ; précoce d'une semaine à deux mois ; conventionnelle après plus de deux mois.","ITI_2018_LOAD","Définitions (base de consensus ITI ; fondation liée à un fabricant d'implants : à signaler au relecteur)"),
 ("Correspondance pratique : mise en esthétique immédiate surtout pour la dent unitaire ; mise en charge immédiate surtout pour les bridges complets sur plusieurs implants.","ITI_2013_EDENT","Précision apportée par le Dr Darmon le 16 décembre 2026 ; cohérente avec les consensus ITI 2013 (unitaire, édenté complet)"),
 ("Dent unitaire : preuve comparative élevée pour la mise en charge immédiate et conventionnelle (survie, os marginal) ; conditions : stabilité primaire, absence de contre-indication, bénéfice supérieur au risque ; secteur esthétique exigeant : données sur les tissus mous insuffisantes, prudence et expérience ; molaire maxillaire : mise en charge conventionnelle de choix.","ITI_2013_UNIT","Énoncé de consensus et recommandations"),
 ("Extraction-implantation et restauration immédiate (1A) : survie moyenne 98 % ; réservée aux avantages pour le patient, à une expérience élevée et à des conditions locales (parois intactes, paroi vestibulaire d'au moins 1 mm, tissus épais, pas d'infection aiguë, stabilité primaire). Les seuils de couple diffèrent entre ITI et Cochrane : non repris dans l'article.","ITI_2018_LOAD","Énoncés CS2, CS5 et recommandations cliniques"),
 ("Édenté complet : preuve élevée que la mise en charge immédiate avec prothèse provisoire fixe monobloc est aussi prévisible que précoce ou conventionnelle (mandibule et maxillaire) ; 2 à 10 implants à la mandibule, 4 à 12 au maxillaire ; avantages : fonction fixe immédiate, moins de gêne qu'une prothèse amovible provisoire, traitement plus court ; traitement complexe ; stabilité primaire à confirmer implant par implant ; chirurgie simultanée (augmentation, sinus) = contre-indication relative ; nombre et répartition selon le plan prothétique, l'arcade et le volume osseux.","ITI_2013_EDENT","Énoncés de consensus et recommandations (ITI CC 2013)"),
 ("26 essais, 1 217 participants, 2 120 implants (unitaires à édentés complets) ; pas de différence nette d'échec la première année (prothèse RR 1,90 ; implant RR 1,50) ; preuve de très faible qualité ; stabilité élevée prérequise ; recherche du 8 juin 2012.","ESPOSITO_LOAD_2013","Page Cochrane, résumé"),
 ("Point de vue du patient (partiellement édenté) : pas de différence entre provisoire immédiat et mise en charge conventionnelle.","ITI_2018_PROM","Énoncé de consensus 1"),
],
),
# ------------------------------------------------------------------ 20
dict(
slug="implants-et-traitements-de-l-osteoporose",
title="Implants et traitements de l'ostéoporose : ce qu'il faut signaler",
cat="Implants",
date="2027-03-15",
lede="Certains médicaments de l'ostéoporose sont associés à une complication rare de la mâchoire, l'ostéonécrose. Faut-il renoncer à un implant ? Faut-il arrêter son traitement ? Ce que disent les recommandations.",
card="Un risque rare, des précautions connues : signalez votre traitement et ne l'arrêtez pas de vous-même.",
key=[
 "Les bisphosphonates et le dénosumab, utilisés contre l'ostéoporose, exposent à un risque rare d'ostéonécrose de la mâchoire.",
 "À doses utilisées pour l'ostéoporose, ce risque est très faible ; il est bien plus élevé avec les doses utilisées contre le cancer.",
 "Un traitement de l'ostéoporose ne contre-indique pas les soins dentaires. Un implant reste possible, avec des précautions et une information spécifique.",
 "N'arrêtez pas votre traitement de vous-même : signalez-le à votre chirurgien-dentiste, qui organisera les soins avec votre médecin si besoin.",
],
sections=[
("onm","Qu'est-ce que l'ostéonécrose de la mâchoire ?",
'''<p>Selon la société américaine de chirurgie orale et maxillo-faciale (AAOMS), on parle d'ostéonécrose de la mâchoire liée à un médicament lorsque de l'os reste exposé dans la bouche, ou accessible par une petite ouverture de la gencive, pendant plus de huit semaines chez une personne traitée, actuellement ou par le passé, par certains médicaments (dont les médicaments qui freinent la destruction de l'os), en l'absence de radiothérapie ou de métastase au niveau des mâchoires.</p>
<p>Le geste le plus souvent en cause est l'extraction d'une dent. Une maladie des gencives ou une infection au bout d'une racine sont aussi des facteurs de risque reconnus.</p>'''),
("risque","Un risque très faible à doses d'ostéoporose",
'''<p>Les estimations de l'AAOMS (2022) chez les personnes traitées pour une ostéoporose :</p>
<ul class="check-list">
<li><strong>bisphosphonates par la bouche</strong> : 5 cas ou moins pour 10 000 personnes ;</li>
<li><strong>acide zolédronique en perfusion</strong> : 2 cas ou moins pour 10 000 personnes ;</li>
<li><strong>dénosumab</strong> : de 4 à 30 cas pour 10 000 personnes, le chiffre le plus élevé venant d'un suivi de dix ans.</li>
</ul>
<p>Le risque est beaucoup plus élevé chez les personnes qui reçoivent ces médicaments pour des métastases osseuses d'un cancer, à des doses plus fortes.</p>'''),
("implant","Et l'implant ?",
'''<p>Selon la fiche du Groupe de recherche et d'information sur les ostéoporoses (GRIO), un traitement aux doses de l'ostéoporose ne contre-indique pas les soins dentaires, et les extractions et les implants restent possibles, avec une bonne hygiène et des précautions décidées par le praticien. Aux doses utilisées contre le cancer, la pose d'implants est contre-indiquée.</p>
<p>L'AAOMS reconnaît que les données sur les implants chez les personnes traitées pour une ostéoporose sont peu solides et parfois contradictoires. Si un implant est posé, elle recommande d'informer le patient du faible risque d'ostéonécrose et du risque d'échec de l'implant, puis de prévoir un suivi régulier à long terme.</p>'''),
("arreter","Faut-il arrêter son traitement ?",
'''<p>Pas de vous-même. Le GRIO estime qu'il n'y a pas d'intérêt à arrêter le traitement de l'ostéoporose pour une extraction ou un implant. L'AAOMS n'a pas trouvé de consensus sur l'intérêt d'une pause du traitement. Pour le dénosumab, les deux sources indiquent que l'intervention peut être programmée en tenant compte de la date des injections. Cette organisation se décide entre votre médecin et votre chirurgien-dentiste : ne décalez pas une injection de vous-même.</p>
<p>La HAS rappelle aussi de toujours signaler ces traitements au chirurgien-dentiste, car ils peuvent modifier la conduite à tenir.</p>'''),
],
resume="Les traitements de l'ostéoporose exposent à un risque très faible d'ostéonécrose de la mâchoire. Ils ne contre-indiquent pas les soins dentaires, et un implant reste possible avec des précautions et une information spécifique. L'essentiel : signaler son traitement, ne pas l'arrêter de soi-même, et consulter en cas de douleur, de dent qui bouge ou de saignement des gencives.",
refs=["AAOMS_2022","GRIO_ONM","HAS_ATB_2026"],
related=["implant-dentaire-le-parcours-evalue-par-la-has","antibiotiques-chez-le-dentiste-ce-que-recommande-la-has","manque-d-os-avant-un-implant-la-greffe-osseuse"],
claims=[
 ("Définition : traitement antirésorbeur ou antiangiogénique actuel ou passé ; os exposé ou palpable à la sonde depuis plus de huit semaines ; pas de radiothérapie ni de métastase des mâchoires. Avulsion : 62 à 82 % des cas ; maladie parodontale ou périapicale : facteur de risque.","AAOMS_2022","Définition (p. 3) et facteurs de risque"),
 ("Risque à doses d'ostéoporose : bisphosphonates oraux ≤ 0,05 % ; zolédronate ≤ 0,02 % ; dénosumab 0,04 à 0,3 % (0,3 % sur dix ans) ; risque nettement plus élevé en cancérologie.","AAOMS_2022","Tableau 1 (p. 7-8) et communiqué de l'AAOMS (moins de 5 % en cancérologie)"),
 ("Implants chez les patients ostéoporotiques : données peu solides et contradictoires ; si pose, consentement éclairé (faible risque d'ostéonécrose, échec précoce ou tardif) et suivi à long terme ; pause thérapeutique : pas de consensus ; dénosumab : chirurgie 3 à 4 mois après la dernière dose, reprise 6 à 8 semaines après.","AAOMS_2022","p. 11-14"),
 ("Doses anti-ostéoporotiques : pas de contre-indication aux soins dentaires ; avulsions et implants possibles avec bonne hygiène et précautions ; implants contre-indiqués à dose oncologique ; pas d'intérêt à arrêter le traitement ; dénosumab : 3 à 4 mois après la dernière dose, reprise 6 à 8 semaines après ; consulter en cas de douleur, mobilité dentaire ou saignement gingival. Les schémas d'antibiotiques de la fiche ne sont volontairement pas repris (voir la recommandation HAS de 2026).","GRIO_ONM","Fiche GRIO (modifiée le 8 juillet 2025)"),
 ("Signaler les traitements de l'ostéoporose au chirurgien-dentiste : ils peuvent modifier la conduite à tenir.","HAS_ATB_2026","PDF, p. 9"),
],
),
]
