# -*- coding: utf-8 -*-
"""Enrichissements des articles 14 à 20 : visuels, sections complémentaires, glossaire, questions fréquentes.

Chaque affirmation nouvelle reprend une source déjà citée dans l'article (voir claims_more).
"""
from visuels_blog import *

ENRICH_3 = {}

# ------------------------------------------------------------------ 14
ENRICH_3["bains-de-bouche-quand-sont-ils-utiles"] = dict(
seo_title="Bains de bouche : à quoi servent-ils ?",
meta="Bain de bouche et gencives : un complément du brossage dans certains cas, jamais un remplaçant. Ce que disent les recommandations européennes et la Cochrane.",
figs={
"quand": verdict_table([
 ("Brossage des dents, manuel ou électrique", "oui", "Moyen principal de contrôle de la plaque."),
 ("Brossage entre les dents", "oui", "De préférence avec des brossettes interdentaires."),
 ("Chlorhexidine pendant le traitement d'une parodontite", "ouv", "Pour une durée limitée, dans des cas précis."),
 ("Antiseptique pendant le suivi après une parodontite", "cas", "Dans des cas précis, en complément du brossage."),
 ("Si un bain de bouche est utilisé pendant ce suivi : chlorhexidine, huiles essentielles ou chlorure de cétylpyridinium", "sug", ""),
], "Ce que disent les recommandations européennes de 2020 sur le brossage et les antiseptiques.", head=("Pratique", "Position"), label="Brossage et bains de bouche : les recommandations"),
"chlorhexidine": cards([
 ("Ce qui s'améliore", "La plaque diminue nettement (preuve de qualité élevée). L'inflammation des gencives diminue un peu."),
 ("Les inconvénients", "Coloration des dents après quatre semaines ou plus, modification du goût, effets sur la muqueuse, sensation de brûlure."),
], "La chlorhexidine en bain de bouche, en plus du brossage : bilan de la revue Cochrane de 2017 (51 études).", label="Chlorhexidine : avantages et inconvénients"),
},
more=[
("duree", "Pourquoi une durée limitée ?",
 """<p>Les recommandations européennes prévoient la chlorhexidine en bain de bouche pour une durée limitée, et soulignent qu'il reste à préciser combien de temps utiliser les antiseptiques pendant le suivi. Parmi les effets indésirables étudiés, la coloration des dents est le plus notable, et la revue Cochrane la constate après quatre semaines d'utilisation ou plus. C'est pourquoi le produit, la durée et le moment se décident avec le praticien.</p>"""),
],
gloss=[
 ("Antiseptique", "Produit qui réduit le nombre de bactéries. En bain de bouche, il complète le brossage sans le remplacer."),
 ("Chlorhexidine", "Antiseptique le plus étudié en bain de bouche. Il peut colorer les dents en cas d'utilisation prolongée."),
 ("Plaque dentaire", "Film de bactéries qui se forme en permanence sur les dents ; le brossage l'élimine."),
 ("Brossette interdentaire", "Petite brosse qui passe entre les dents, là où la brosse à dents n'accède pas."),
],
ask=[
 "Un bain de bouche est-il utile dans ma situation, et lequel ?",
 "Pendant combien de temps dois-je l'utiliser ?",
 "Mes brossettes interdentaires sont-elles adaptées à mes espaces ?",
],
faq=[
 ("Un bain de bouche peut-il remplacer le brossage ?",
  "Non. Les recommandations européennes présentent les bains de bouche antiseptiques comme des compléments du brossage des dents et entre les dents, pas comme des remplaçants."),
 ("La chlorhexidine est-elle efficace ?",
  "Selon la revue Cochrane de 2017, elle réduit nettement la plaque lorsqu'elle est utilisée en plus du brossage. L'inflammation des gencives diminue aussi, mais d'une quantité que les auteurs ne jugent pas cliniquement importante."),
 ("Pourquoi mes dents se colorent-elles avec un bain de bouche à la chlorhexidine ?",
  "C'est l'effet indésirable le plus fréquent : la revue Cochrane constate une coloration des dents après quatre semaines d'utilisation ou plus. C'est une des raisons pour lesquelles ce produit est prévu pour une durée limitée."),
 ("Quels bains de bouche sont suggérés après une parodontite ?",
  "Pendant le suivi, si un bain de bouche est utilisé, les recommandations européennes suggèrent des produits contenant de la chlorhexidine, des huiles essentielles ou du chlorure de cétylpyridinium. Leur utilisation se décide au cas par cas avec le praticien."),
 ("Mes gencives saignent : un bain de bouche suffit-il ?",
  "Un saignement des gencives est un signe à faire examiner. Le bain de bouche ne remplace ni le brossage, ni cet examen : voir l'article « Gencives qui saignent : comprendre la gingivite »."),
],
claims_more=[
 ("Tableau : reprend R1.1 (texte d'accompagnement), R2.13 et R4.10 à R4.13.","S3_2020","Texte intégral, PMC"),
 ("Cartes et FAQ : reprennent les résultats de la revue Cochrane cités dans le corps de l'article.","JAMES_2017","Résumé"),
],
)

# ------------------------------------------------------------------ 15
ENRICH_3["brosse-a-dents-electrique-ou-manuelle"] = dict(
seo_title="Brosse électrique ou manuelle ?",
meta="Brosse à dents électrique ou manuelle : ce que montre la revue Cochrane sur la plaque et la gingivite, et pourquoi le geste compte autant que l'outil.",
figs={
"resultats": bars([
 ("Plaque, après 1 à 3 mois", 11, ""),
 ("Plaque, au-delà de 3 mois", 21, ""),
 ("Inflammation des gencives, après 1 à 3 mois", 6, ""),
 ("Inflammation des gencives, au-delà de 3 mois", 11, ""),
], 25, " %", "Réduction supplémentaire obtenue avec la brosse électrique par rapport à la brosse manuelle (revue Cochrane de 2014, preuve de qualité modérée). L'importance clinique de ces écarts reste incertaine.", label="Brosse électrique comparée à la brosse manuelle"),
"choisir": cards([
 ("Brosse manuelle", "Valable, si le brossage est soigneux et régulier."),
 ("Brosse électrique", "Valable, avec un léger avantage dans les études sur la plaque et l'inflammation."),
 ("Dans les deux cas", "Le brossage entre les dents reste nécessaire."),
], "Les recommandations européennes considèrent les deux types de brosse comme valables.", label="Choisir sa brosse"),
},
more=[
("lire", "Comment lire ces pourcentages ?",
 """<p>Ces pourcentages comparent des scores de plaque et d'inflammation entre deux groupes de participants. Ils ne disent pas combien de dents seront gardées à long terme : les auteurs de la revue indiquent justement que le bénéfice à long terme pour la santé bucco-dentaire reste incertain. Les résultats varient aussi beaucoup d'une étude à l'autre.</p>"""),
],
gloss=[
 ("Revue Cochrane", "Revue systématique réalisée selon les méthodes de la Cochrane, un réseau international indépendant."),
 ("Plaque dentaire", "Film de bactéries qui se forme en permanence sur les dents ; le brossage l'élimine."),
 ("Gingivite", "Inflammation de la gencive liée à la plaque ; elle est réversible."),
 ("Mouvement rotatif oscillant", "Mouvement d'une tête de brosse ronde qui tourne alternativement dans un sens puis dans l'autre."),
],
ask=[
 "Pouvez-vous vérifier ma technique de brossage ?",
 "Une brosse électrique serait-elle utile dans ma situation ?",
 "Quelles brossettes interdentaires me conviennent ?",
],
faq=[
 ("La brosse électrique est-elle meilleure ?",
  "Dans la revue Cochrane, elle réduit un peu plus la plaque et l'inflammation des gencives que la brosse manuelle. L'écart est modeste, la preuve de qualité modérée, et le bénéfice à long terme reste incertain."),
 ("Une brosse manuelle suffit-elle ?",
  "Oui, si le brossage est soigneux. Les recommandations européennes présentent la brosse manuelle et la brosse électrique comme des moyens valables de contrôler la plaque."),
 ("La brosse électrique abîme-t-elle les gencives ?",
  "Dans la revue Cochrane, peu d'études ont rapporté des effets indésirables, et ceux qui l'ont été étaient localisés et temporaires."),
 ("Avec une brosse électrique, peut-on se passer des brossettes ?",
  "Non. Le brossage entre les dents complète le brossage, quel que soit le type de brosse."),
],
claims_more=[
 ("Graphique : pourcentages de la revue Cochrane (plaque -11 % et -21 % ; gingivite -6 % et -11 %).","YAACOB_2014","Résumé en langage simple"),
 ("Cartes et FAQ : reprennent R1.1 et R4.5.","S3_2020","Texte intégral, PMC"),
],
)

# ------------------------------------------------------------------ 16
ENRICH_3["tabac-et-gencives-pourquoi-arreter"] = dict(
seo_title="Tabac et gencives : pourquoi arrêter",
meta="Le tabac augmente le risque de parodontite ; l'arrêt le ramène à celui des non-fumeurs et améliore le traitement. Les études et les aides disponibles.",
figs={
"arret": bars([
 ("Fumeurs", 1.82, ""),
 ("Anciens fumeurs", 0.97, ""),
 ("Personnes n'ayant jamais fumé (référence)", 1, ""),
], 2, "", "Risque relatif de parodontite par rapport aux personnes n'ayant jamais fumé (revue de 2019, six études). Chez les anciens fumeurs, la différence avec les non-fumeurs n'est pas significative.", label="Risque de parodontite selon le tabagisme"),
"aide": flow([
 ("En parler", "Le chirurgien-dentiste aborde le tabac dans le cadre du traitement des gencives."),
 ("Un traitement adapté", "Il peut prescrire des substituts nicotiniques, remboursés sur ordonnance."),
 ("Un accompagnement", "Tabac info service propose un suivi par téléphone au 39 89."),
], "L'aide à l'arrêt du tabac fait partie du traitement recommandé de la parodontite.", label="Se faire aider pour arrêter"),
},
more=[
("implants", "Et si j'ai un projet d'implant ?",
 """<p>Pour les implants, le consensus mondial de 2017 juge les données sur le tabac moins tranchées que pour la plaque. La recommandation européenne de 2023 recommande néanmoins l'aide à l'arrêt du tabac aux personnes qui ont ou vont avoir des implants. Voir l'article « Peut-on poser un implant après une parodontite ? ».</p>"""),
],
gloss=[
 ("Risque relatif", "Rapport entre le risque d'un groupe et celui d'un groupe de référence. Un risque relatif de 1,85 correspond à un risque augmenté de 85 %."),
 ("Parodontite", "Maladie inflammatoire des tissus qui soutiennent les dents, avec une perte progressive de l'os."),
 ("Substituts nicotiniques", "Médicaments qui apportent de la nicotine sans fumée (patchs, gommes, pastilles) pour aider à arrêter."),
 ("Soins parodontaux de soutien", "Visites régulières après le traitement de la parodontite, pour éviter la récidive."),
],
ask=[
 "Mon tabagisme joue-t-il un rôle dans l'état de mes gencives ?",
 "Pouvez-vous me prescrire des substituts nicotiniques ?",
 "Vers qui m'orienter pour être accompagné dans mon arrêt ?",
],
faq=[
 ("Le tabac augmente-t-il vraiment le risque de parodontite ?",
  "Oui. En combinant 14 études qui suivent des personnes dans le temps, une revue de 2018 estime que fumer augmente ce risque de 85 %."),
 ("Arrêter de fumer change-t-il quelque chose pour les gencives ?",
  "Oui. Selon une revue de 2019 qui repose sur peu d'études, le risque de parodontite des anciens fumeurs n'est pas différent de celui des personnes qui n'ont jamais fumé, et l'arrêt améliore modestement les résultats du traitement non chirurgical."),
 ("Mon chirurgien-dentiste peut-il m'aider à arrêter ?",
  "Oui. Les recommandations européennes font de l'aide à l'arrêt du tabac une partie du traitement de la parodontite, et le chirurgien-dentiste peut prescrire des substituts nicotiniques, remboursés sur ordonnance."),
 ("Où trouver un accompagnement ?",
  "Tabac info service propose un accompagnement par téléphone au 39 89, ainsi qu'un site internet et une application."),
],
claims_more=[
 ("Graphique : RR 1,82 (fumeurs) et 0,97 (anciens fumeurs) par rapport aux non-fumeurs.","LEITE_2019","Résumé"),
 ("Étapes de l'aide : reprennent R1.6 et la page Tabac info service.","TIS_TRAITEMENT","Page Santé.fr / Tabac info service"),
 ("Implants : données moins tranchées (consensus 2017) ; aide à l'arrêt recommandée (EFP 2023).","S3_PERI_2023","R5.7"),
 ("FAQ : reprend les résultats de la revue de 2018.","LEITE_2018","Résumé"),
],
)

# ------------------------------------------------------------------ 17
ENRICH_3["grossesse-et-gencives"] = dict(
seo_title="Grossesse et gencives",
meta="Gingivite de grossesse, épulis, examen dentaire pris en charge : ce que disent la Fédération européenne de parodontologie et la Cochrane.",
figs={
"gingivite": flow([
 ("Pendant la grossesse", "L'inflammation des gencives augmente, avec un pic le plus souvent au troisième trimestre."),
 ("Environ trois mois après l'accouchement", "Elle revient en général au niveau du premier trimestre, sans atteinte durable."),
], "L'évolution habituelle de la gingivite de grossesse, selon le rapport de la Fédération européenne de parodontologie.", label="Évolution de la gingivite de grossesse"),
"examen": flow([
 ("Déclaration de grossesse", "Votre caisse d'Assurance maladie vous envoie une invitation et l'imprimé de prise en charge."),
 ("À partir du 4e mois de grossesse", "Vous prenez rendez-vous chez le chirurgien-dentiste et vous lui présentez cet imprimé."),
 ("Jusqu'au dernier jour du 6e mois après l'accouchement", "L'examen reste possible, intégralement pris en charge, sans avance de frais."),
], "L'examen de prévention bucco-dentaire lié à la maternité.", label="Examen de prévention et grossesse"),
},
more=[
("gestes", "Au quotidien",
 """<ul class="check-list">
<li>Poursuivez le brossage des dents et entre les dents, même si les gencives saignent : le saignement est un signe d'inflammation, pas une raison d'arrêter.</li>
<li>Signalez votre grossesse au chirurgien-dentiste.</li>
<li>Profitez de l'examen de prévention pris en charge pour faire le point.</li>
</ul>"""),
],
gloss=[
 ("Gingivite de grossesse", "Inflammation des gencives liée à la plaque et accentuée par les modifications hormonales de la grossesse."),
 ("Épulis de grossesse", "Petite boule rouge de la gencive qui saigne facilement ; on parle aussi de granulome gravidique."),
 ("Pré-éclampsie", "Complication de la grossesse associant notamment une hypertension artérielle."),
 ("Essai randomisé", "Étude dans laquelle les participants sont répartis au hasard entre deux prises en charge, pour les comparer."),
],
ask=[
 "Mes gencives saignent depuis le début de ma grossesse : faut-il les traiter maintenant ?",
 "Quels soins peuvent être faits pendant ma grossesse ?",
 "Comment adapter mon brossage pendant cette période ?",
],
faq=[
 ("Est-il normal que mes gencives saignent pendant la grossesse ?",
  "C'est fréquent : selon les études, de 38 % à près de 94 % des femmes enceintes présentent une gingivite. Les hormones y jouent un rôle. Le saignement reste un signe d'inflammation qui mérite d'être examiné."),
 ("La gingivite de grossesse disparaît-elle après l'accouchement ?",
  "En général, environ trois mois après l'accouchement, l'inflammation revient au niveau du premier trimestre, sans atteinte durable."),
 ("Peut-on soigner ses gencives pendant la grossesse ?",
  "Dans la revue Cochrane de 2017, aucune des études qui les ont recherchés n'a rapporté d'effet indésirable du traitement des gencives pendant la grossesse. Le chirurgien-dentiste adapte les soins à votre situation."),
 ("Soigner mes gencives évite-t-il un accouchement prématuré ?",
  "Ce n'est pas démontré. La revue Cochrane ne montre pas de différence nette sur les naissances avant 37 semaines. Elle suggère une possible réduction des bébés de moins de 2,5 kg, avec une preuve de faible qualité."),
 ("L'examen chez le dentiste est-il pris en charge ?",
  "Oui. Un examen de prévention bucco-dentaire est intégralement pris en charge, sans avance de frais, à partir du 4e mois de grossesse et jusqu'au dernier jour du 6e mois après l'accouchement."),
],
claims_more=[
 ("Évolution de la gingivite et conseils : reprennent le rapport EFP cité dans le corps de l'article.","EFP_GROSSESSE","Sections gingivite de grossesse"),
 ("Étapes de l'examen : reprennent la page service-public.gouv.fr.","SP_GROSSESSE","Page vérifiée le 7 août 2026"),
 ("FAQ : reprend les résultats de la revue Cochrane.","IHEOZOR_2017","Page Cochrane"),
],
)

# ------------------------------------------------------------------ 18
ENRICH_3["manque-d-os-avant-un-implant-la-greffe-osseuse"] = dict(
seo_title="Manque d'os avant un implant",
meta="Greffe osseuse, comblement du sinus ou implants courts : ce que comparent les revues Cochrane quand l'os manque avant un implant, et leurs limites.",
figs={
"greffe": cards([
 ("Augmenter l'os en largeur ou en hauteur", "Plusieurs techniques existent ; aucune ne s'est montrée préférable. Complications fréquentes, surtout en hauteur."),
 ("Combler le sinus", "Permet d'ajouter de la hauteur d'os à l'arrière de la mâchoire du haut. Complications plus fréquentes qu'avec des implants courts."),
 ("Utiliser des implants plus courts", "Alternative étudiée dans certaines situations, avec moins de complications dans les essais."),
], "Trois façons de répondre à un manque d'os, d'après les revues Cochrane.", label="Solutions en cas de manque d'os"),
"sinus": verdict_table([
 ("Comblement du sinus ou implants courts (hauteur d'os de 4 à 9 mm)", "inc", "Les données ne permettent pas de départager les deux options sur l'échec."),
 ("Complications du comblement du sinus", "assoc", "Plus fréquentes qu'avec des implants courts."),
 ("Une technique de comblement meilleure que les autres", "inc", "Aucune ne s'est montrée supérieure."),
], "Comblement du sinus : ce que montre la revue Cochrane de 2014 (18 essais).", head=("Question", "Réponse des études"), label="Comblement du sinus : ce que montrent les études"),
},
more=[
("limites", "Des études encore limitées",
 """<p>Les deux revues Cochrane reposent sur un petit nombre d'essais, souvent avec un risque de biais élevé, et la revue sur l'augmentation osseuse en largeur et en hauteur s'appuie sur une recherche de 2009. Elles ne permettent donc pas de désigner une technique valable pour tous : le choix se fait au cas par cas.</p>"""),
],
gloss=[
 ("Greffe osseuse", "Ajout d'os ou d'un substitut osseux pour augmenter le volume d'os avant ou pendant la pose d'un implant."),
 ("Sinus maxillaire", "Cavité naturelle située au-dessus des dents du fond de la mâchoire du haut."),
 ("Élévation du plancher du sinus", "Intervention qui augmente la hauteur d'os sous le sinus ; on parle aussi de comblement du sinus ou de « sinus lift »."),
 ("Substitut osseux", "Matériau qui remplace l'os prélevé sur le patient."),
 ("Implant court", "Implant de faible longueur, étudié comme alternative à une augmentation osseuse."),
],
ask=[
 "Le volume d'os est-il suffisant pour un implant dans mon cas ?",
 "Quelles options existent si l'os manque, avec leurs avantages et leurs risques ?",
 "Si une greffe est nécessaire, quelles en sont les suites habituelles ?",
],
faq=[
 ("Une greffe osseuse est-elle toujours nécessaire avant un implant ?",
  "Non. Elle dépend du volume d'os disponible. Dans certaines situations, des implants plus courts sont une alternative étudiée."),
 ("Quelle technique de greffe est la meilleure ?",
  "Les revues Cochrane ne permettent pas de le dire : plusieurs techniques donnent des résultats, et aucune ne s'est montrée préférable aux autres."),
 ("Une greffe comporte-t-elle des risques ?",
  "Oui. Les complications sont fréquentes après une augmentation osseuse en hauteur, et plus fréquentes après un comblement du sinus qu'avec des implants courts : sinusite, infection, saignement notamment."),
 ("Un antibiotique est-il prévu ?",
  "Pour une greffe osseuse ou une élévation du sinus, la HAS recommande une antibioprophylaxie dans la population générale. Votre chirurgien-dentiste l'adapte à votre situation."),
],
claims_more=[
 ("Cartes, tableau et FAQ : reprennent les deux revues Cochrane citées dans le corps de l'article.","ESPOSITO_SINUS_2014","Page Cochrane"),
 ("Limites : peu d'essais, risque de biais, recherche de 2009.","ESPOSITO_AUG_2009","Page Cochrane"),
 ("FAQ antibioprophylaxie : reprend la recommandation HAS.","HAS_ATB_2026","PDF, tableaux 3 et 13"),
],
)

# ------------------------------------------------------------------ 19
ENRICH_3["implant-et-dent-le-meme-jour-mise-en-charge-immediate"] = dict(
seo_title="Implant et dent le même jour",
meta="Mise en esthétique immédiate (dent unitaire) ou mise en charge immédiate (bridge complet) : ce que disent la Cochrane et les consensus de l'ITI.",
figs={
"definitions": cards([
 ("Mise en esthétique immédiate", "Dent provisoire fixée dans la semaine, sans contact avec les dents opposées. Surtout pour une dent unitaire."),
 ("Mise en charge immédiate", "Prothèse fixée dans la semaine, en contact avec les dents opposées : elle sert à mâcher. Surtout pour un bridge complet sur plusieurs implants."),
], "Deux protocoles différents, selon que la prothèse provisoire participe ou non à la mastication (définitions du consensus de l'ITI de 2018).", label="Mise en esthétique et mise en charge immédiates"),
"esthetique": verdict_table([
 ("Dent unitaire, survie de l'implant et os autour de l'implant", "oui", "Données solides pour la mise en charge immédiate comme conventionnelle."),
 ("Dent unitaire à l'avant, esthétique très exigeante", "cas", "Données sur la gencive insuffisantes : prudence et expérience."),
 ("Molaire du haut", "evit", "La mise en charge conventionnelle reste le protocole de choix."),
 ("Implant stable dès sa pose", "oui", "Condition préalable."),
], "Dent unitaire : ce que dit le consensus de l'ITI de 2013.", head=("Situation", "Position"), label="Dent unitaire : mise en charge immédiate"),
"fonction": verdict_table([
 ("Bridge provisoire fixe d'un seul tenant sur plusieurs implants", "oui", "Aussi prévisible que la mise en charge précoce ou conventionnelle."),
 ("Stabilité vérifiée pour chaque implant", "oui", "Avant toute mise en charge."),
 ("Augmentation osseuse ou comblement du sinus réalisé en même temps", "cas", "Contre-indication relative."),
 ("Solution de repli prévue dès la planification", "oui", ""),
], "Mâchoire entièrement édentée : ce que disent les consensus de l'ITI de 2013 et 2018.", head=("Élément", "Position"), label="Bridge complet : mise en charge immédiate"),
},
more=[
("repli", "Pourquoi prévoir un plan B ?",
 """<p>La décision finale dépend souvent de ce que le praticien constate pendant l'intervention, notamment la stabilité de chaque implant. C'est pourquoi les consensus de l'ITI recommandent d'inclure dès le départ, dans la planification et dans l'information du patient, une solution alternative : par exemple une dent provisoire sans contact au lieu d'une mise en charge, ou une attente de la cicatrisation avant de fixer la prothèse.</p>"""),
],
gloss=[
 ("Mise en esthétique immédiate", "Pose dans la semaine d'une dent provisoire qui ne touche pas les dents opposées ; on parle aussi de restauration immédiate."),
 ("Mise en charge immédiate", "Pose dans la semaine d'une prothèse en contact avec les dents opposées, qui sert à mâcher."),
 ("Occlusion", "Contact entre les dents du haut et celles du bas lorsque la bouche se ferme."),
 ("Stabilité primaire", "Stabilité de l'implant dans l'os au moment même de sa pose."),
 ("Bridge complet sur implants", "Prothèse fixe qui remplace toutes les dents d'une mâchoire, vissée sur plusieurs implants."),
],
ask=[
 "Dans mon cas, s'agit-il d'une mise en esthétique ou d'une mise en charge immédiate ?",
 "Que se passera-t-il si un implant n'est pas assez stable le jour de la pose ?",
 "Quelles précautions devrai-je prendre pour manger pendant la cicatrisation ?",
],
faq=[
 ("Quelle différence entre mise en esthétique et mise en charge immédiates ?",
  "Dans les deux cas, une prothèse provisoire est fixée dans la semaine qui suit la pose. En mise en esthétique immédiate, elle ne touche pas les dents opposées et ne sert pas à mâcher ; en mise en charge immédiate, elle est en contact avec elles et sert à mâcher."),
 ("Peut-on avoir une dent provisoire le jour de la pose d'un implant unitaire ?",
  "Dans certaines situations, oui, avec une dent provisoire maintenue hors contact. Le consensus de l'ITI pose des conditions, dont un implant stable, et appelle à la prudence lorsque l'esthétique est très exigeante."),
 ("Peut-on avoir toutes ses dents fixes dès la pose des implants ?",
  "Pour une mâchoire entièrement édentée, un bridge provisoire fixe d'un seul tenant, vissé sur plusieurs implants, peut être mis en charge immédiatement lorsque les conditions sont réunies. C'est un traitement complexe, qui demande une sélection rigoureuse des cas."),
 ("Est-ce aussi fiable qu'une attente de plusieurs mois ?",
  "Les consensus de l'ITI rapportent des résultats comparables lorsque les conditions sont réunies. La revue Cochrane ne montre pas de différence nette d'échec la première année, mais juge la preuve de très faible qualité."),
],
claims_more=[
 ("Cartes : reprennent les définitions de l'ITI 2018 et la précision du Dr Darmon.","ITI_2018_LOAD","Définitions"),
 ("Tableau dent unitaire : reprend le consensus ITI 2013 sur les implants unitaires.","ITI_2013_UNIT","Énoncé et recommandations"),
 ("Tableau bridge complet : reprend le consensus ITI 2013 sur les édentés complets et la recommandation ITI 2018 sur les solutions alternatives.","ITI_2013_EDENT","Énoncés et recommandations"),
 ("FAQ : reprend le corps de l'article.","ESPOSITO_LOAD_2013","Page Cochrane"),
],
)

# ------------------------------------------------------------------ 20
ENRICH_3["implants-et-traitements-de-l-osteoporose"] = dict(
seo_title="Implants et ostéoporose",
meta="Bisphosphonates, dénosumab et implants dentaires : un risque rare d'ostéonécrose de la mâchoire, des précautions connues. Ce que disent l'AAOMS et le GRIO.",
figs={
"risque": cards([
 ("Bisphosphonates par la bouche", "5 cas ou moins pour 10 000 personnes traitées pour une ostéoporose."),
 ("Acide zolédronique en perfusion", "2 cas ou moins pour 10 000 personnes traitées pour une ostéoporose."),
 ("Dénosumab", "De 4 à 30 cas pour 10 000 personnes traitées pour une ostéoporose."),
], "Risque estimé d'ostéonécrose de la mâchoire aux doses de l'ostéoporose (AAOMS, 2022). Il est beaucoup plus élevé aux doses utilisées contre le cancer.", label="Risque d'ostéonécrose de la mâchoire"),
"implant": verdict_table([
 ("Soins dentaires courants, traitement aux doses de l'ostéoporose", "poss", "Le traitement ne les contre-indique pas."),
 ("Implant, traitement aux doses de l'ostéoporose", "cas", "Possible avec une bonne hygiène, des précautions et une information spécifique."),
 ("Implant, traitement aux doses utilisées contre le cancer", "contre", ""),
 ("Arrêter son traitement de soi-même", "evit", "L'organisation éventuelle se décide entre le médecin et le chirurgien-dentiste."),
], "Ce que disent la fiche du GRIO et l'AAOMS.", head=("Situation", "Position"), label="Implants et traitements de l'ostéoporose"),
},
more=[
("signes", "Quand consulter rapidement ?",
 """<p>Si vous suivez un traitement de l'ostéoporose, consultez votre chirurgien-dentiste en cas de douleur, de dent qui bouge ou de saignement des gencives, comme le conseille la fiche du GRIO. Une maladie des gencives ou une infection dentaire sont des facteurs de risque d'ostéonécrose : les traiter et garder une bonne hygiène font partie de la prévention.</p>"""),
],
gloss=[
 ("Ostéonécrose de la mâchoire", "Os de la mâchoire qui reste exposé dans la bouche pendant plus de huit semaines, chez une personne traitée par certains médicaments."),
 ("Bisphosphonates", "Médicaments qui freinent la destruction de l'os, utilisés notamment contre l'ostéoporose."),
 ("Dénosumab", "Médicament injectable qui freine la destruction de l'os, utilisé contre l'ostéoporose et, à d'autres doses, en cancérologie."),
 ("Antirésorbeur", "Médicament qui freine la destruction naturelle de l'os."),
],
ask=[
 "Mon traitement de l'ostéoporose change-t-il quelque chose pour mon projet d'implant ?",
 "Faut-il prévoir l'intervention à un moment particulier par rapport à mes injections ?",
 "Quel suivi est prévu après la pose ?",
],
faq=[
 ("Mon traitement de l'ostéoporose m'empêche-t-il d'avoir un implant ?",
  "Pas forcément. Selon la fiche du GRIO, aux doses de l'ostéoporose, les implants restent possibles avec une bonne hygiène et des précautions. L'AAOMS recommande une information spécifique et un suivi régulier à long terme."),
 ("Le risque d'ostéonécrose est-il élevé ?",
  "Il est très faible aux doses de l'ostéoporose : 5 cas ou moins pour 10 000 personnes avec les bisphosphonates par la bouche, et de 4 à 30 cas pour 10 000 avec le dénosumab, selon l'AAOMS."),
 ("Dois-je arrêter mon traitement avant une extraction ou un implant ?",
  "Pas de vous-même. Le GRIO estime qu'il n'y a pas d'intérêt à l'arrêter, et l'AAOMS n'a pas trouvé de consensus sur une pause. Pour le dénosumab, l'intervention peut être programmée en tenant compte des injections, en lien avec votre médecin ; ne décalez pas une injection de vous-même."),
 ("Pourquoi signaler ce traitement à mon chirurgien-dentiste ?",
  "Parce qu'il peut modifier la conduite à tenir, comme le rappelle la HAS. Signalez aussi vos autres traitements et vos maladies."),
],
claims_more=[
 ("Cartes de risque : reprennent le tableau de l'AAOMS.","AAOMS_2022","Tableau 1"),
 ("Tableau et signes d'alerte : reprennent la fiche du GRIO.","GRIO_ONM","Fiche GRIO"),
 ("FAQ : reprend le corps de l'article.","HAS_ATB_2026","PDF, p. 9"),
],
)
