# Veille Kalam & Science — 17 novembre 2026

## Un état quantique qui ne dure que si on l'entretient

**Résumé.** Une équipe chinoise (USTC et Université du Zhejiang) démontre une correction d'erreurs quantiques autonome, sans mesure ni rétroaction, qui prolonge la vie d'un qubit logique au-delà de celle du meilleur qubit physique non protégé (42,7 contre 29,4 millisecondes, et un facteur proche de douze sous bruit magnétique ajouté). Le qubit est encodé dans quatre niveaux d'un ion de calcium ; un second ion évacue en continu, par refroidissement laser, le désordre introduit par les erreurs. La lecture kalamique traite de la raison du besoin d'un agent ('illat al-haja), contingence ou commencement, chez Razi, Taftazani et Iji, de la doctrine de l'accident qui ne dure pas deux instants, de l'argument d'Ibn Sina contre l'analogie du bâtisseur, et du débat interne sur la durée (baqa'). La discussion finale relie l'entretien du qubit à la thèse du besoin continu, sans confondre mécanisme et Créateur.

**Mots clés :** correction d'erreurs quantiques, seuil de rentabilité, ions piégés, dissipation conçue, entropie, 'illat al-haja, imkan, huduth, baqa', tajdid al-khalq.

### Le résultat

Une équipe de l'Université des sciences et technologies de Chine et de l'Université du Zhejiang, dont Yi Li est l'un des premiers auteurs, publie dans Nature Physics une démonstration de correction d'erreurs quantiques autonome qui prolonge la vie d'un qubit au-delà de ce que permet le meilleur qubit physique non protégé (« Beating the break-even point with autonomous quantum error correction », Nature Physics, 2026, DOI 10.1038/s41567-026-03486-y ; version préliminaire arXiv 2504.16746 ; présentation sur Phys.org le 17 novembre 2026). Un qubit est fragile par nature : l'information qu'il porte se dégrade d'elle-même sous l'effet des perturbations de l'environnement (ici, les fluctuations du champ magnétique), et toute l'informatique quantique se heurte à cette dissipation spontanée.

L'équipe a encodé un qubit logique dans quatre niveaux d'énergie internes d'un seul ion de calcium piégé. Le mouvement commun de deux ions sert à absorber le désordre introduit par les erreurs, puis un second ion, dit « refroidisseur », évacue ce désordre par refroidissement laser, ce qui remet le système en état. Le tout se fait sans mesure intermédiaire, sans vérification répétée et sans rétroaction en temps réel. Dans les conditions ordinaires du laboratoire, le qubit protégé a vécu 42,7 millisecondes contre 29,4 pour le meilleur qubit physique ; sous un bruit magnétique ajouté, il a duré presque douze fois plus longtemps que le meilleur qubit non protégé. Les auteurs parlent d'un dépassement du seuil de rentabilité. Il reste à passer à plusieurs qubits logiques et à des opérations entre eux, et un autre groupe (MIT et Caltech) a atteint un seuil comparable par une voie différente.

### Contexte : protéger ce qui ne se protège pas soi-même

L'information classique se protège par la redondance : on copie un bit trois fois et l'on prend la majorité. L'information quantique interdit ce geste, puisqu'un état inconnu ne peut pas être copié (théorème de non-clonage) et qu'une mesure le détruit. Pendant longtemps, on a cru l'informatique quantique impossible pour cette raison. Peter Shor (1995) puis Andrew Steane (1996) montrent pourtant qu'on peut répartir un qubit « logique » sur plusieurs qubits physiques de manière à détecter et corriger les erreurs sans jamais lire l'information elle-même ; le théorème du seuil établit ensuite que, si le taux d'erreur physique est assez bas, la correction peut l'emporter indéfiniment sur la dégradation.

Le passage de la théorie au laboratoire a pris vingt ans. Le jalon décisif est le « seuil de rentabilité » (break-even) : le moment où le qubit logique protégé vit plus longtemps que le meilleur qubit physique disponible dans le même système. Il a été franchi pour la première fois en 2016 à Yale, avec un qubit encodé dans les états d'une cavité micro-onde (Ofek et al., Nature), puis par d'autres codes bosoniques ; Google a montré en 2024 qu'un code de surface sur réseau de qubits supraconducteurs voyait ses erreurs diminuer quand on l'agrandit (« Quantum error correction below the surface code threshold », Nature, 2025). Ces démonstrations reposent presque toutes sur un cycle de mesure, de calcul et de correction, ce qui exige une électronique rapide et introduit ses propres erreurs.

### Méthode : une correction qui ne regarde pas

La correction autonome supprime ce cycle. Au lieu de mesurer l'erreur puis de la corriger, on conçoit une interaction qui ramène automatiquement le système vers l'espace protégé, en transférant l'erreur vers un réservoir que l'on vide en permanence. L'idée, dite de dissipation conçue (reservoir engineering), remonte aux travaux de Poyatos, Cirac et Zoller (1996) et a déjà été exploitée dans les qubits « chats » stabilisés par dissipation à deux photons.

Dans l'expérience de l'USTC, le qubit logique occupe quatre niveaux internes d'un ion de calcium piégé, choisis de manière qu'une fluctuation du champ magnétique fasse sortir l'état de l'espace de code d'une façon reconnaissable. Une impulsion laser couple alors cette sortie au mouvement d'ensemble des deux ions dans le piège : le désordre passe du qubit au mouvement. Le second ion, d'une espèce ou d'un niveau distinct, est refroidi par laser et vide le mouvement de son excitation, c'est-à-dire évacue l'entropie hors du système. Le cycle tourne sans que personne ne lise quoi que ce soit.

### Portée et limites

Le résultat est important à deux titres : il franchit le seuil de rentabilité dans un ion piégé par une voie autonome, et il montre que l'évacuation continue d'entropie peut remplacer la mesure. Ses limites sont nettes. Il s'agit d'un seul qubit logique, sans porte logique entre qubits protégés ; le code protège contre un type d'erreur dominant (le déphasage magnétique), non contre toutes ; et le gain, réel, reste modeste dans les conditions ordinaires (un facteur d'environ 1,5). Le passage à l'échelle, condition de tout calcul utile, est la question ouverte. La convergence avec un résultat comparable obtenu par une autre voie (MIT et Caltech) renforce néanmoins l'idée que la correction autonome est une piste sérieuse.

Un point mérite d'être relevé pour la suite : la correction coûte. Le refroidissement laser consomme de l'énergie pour évacuer l'entropie, comme le principe de Landauer l'exige de tout effacement d'information. Un état protégé n'est pas un état qui se maintient de lui-même, c'est un état que l'on maintient à chaque instant au prix d'un flux.

## Lecture kalamique : le besoin ne cesse pas avec le commencement

### La question : pourquoi le monde a-t-il besoin d'un agent ?

Les théologiens tardifs ont isolé une question qu'ils nomment la raison du besoin ('illat al-haja) : qu'est-ce qui, dans une chose, fait qu'elle dépend d'un agent (mu'aththir) ? Deux réponses s'opposent. La première dit : le commencement (al-huduth). Une chose a besoin d'un agent parce qu'elle n'était pas, puis a été. La seconde dit : la contingence (al-imkan). Une chose a besoin d'un agent parce que, considérée en elle-même, son existence et sa non-existence sont également possibles, et que rien en elle ne fait pencher la balance. La différence paraît mince. Elle commande pourtant la réponse à une autre question, celle de la durée (al-baqa') : une chose qui existe déjà a-t-elle encore besoin de son agent pour continuer d'être ?

### Razi : la contingence ne s'éteint pas avec l'apparition

Fakhr al-Din al-Razi, dans Muhassal Afkar al-Mutaqaddimin wa-l-Muta'akhkhirin (section sur ce qui rend nécessaire l'agent), défend la seconde réponse. Son argument procède en trois temps. D'abord, le commencement est une qualité de l'existence (elle a été précédée par le néant) ; or une qualité de l'existence vient après l'existence, et l'existence vient après l'action de l'agent, qui vient après le besoin. Faire du commencement la raison du besoin, c'est donc placer à l'origine ce qui vient en dernier. Ensuite, ce qui rend une chose dépendante doit être ce qui lui manque, et ce qui lui manque, c'est la suffisance à exister par soi, c'est-à-dire précisément ce que nomme la contingence. Enfin, la contingence est inséparable de la chose : elle était là avant son existence et elle reste là après. Il s'ensuit que le besoin aussi reste là. Une chose produite n'a pas davantage en elle de quoi continuer qu'elle n'avait de quoi commencer.

### La position ash'arite sur la durée

Cette thèse s'accorde avec une doctrine plus ancienne de l'école, formulée par al-Ash'ari lui-même et rapportée par Ibn Furak dans Mujarrad Maqalat al-Ash'ari : l'accident ne dure pas deux instants (al-'arad la yabqa zamanayn). Les qualités des corps (couleur, mouvement, chaleur, composition) sont créées à chaque instant, et ce que nous prenons pour la permanence d'un état est la création renouvelée d'états semblables. Sa'd al-Din al-Taftazani, dans Sharh al-Maqasid (chapitre sur les preuves de l'existence du Créateur), relie les deux doctrines : le monde n'est pas une horloge remontée une fois puis laissée à elle-même. Sa persistance est un don renouvelé autant que son origine.

### Une nuance interne : la durée est-elle une réalité ajoutée ?

Les ash'arites ne s'accordent pas sur la nature de la durée des substances. Al-Ash'ari tenait que la substance dure par un attribut de durée (baqa') créé en elle, distinct de son existence. Al-Baqillani, qui avait d'abord suivi son maître sur ce point, puis Imam al-Haramayn al-Juwayni dans al-Irshad (chapitre sur les accidents), rejettent cette entité supplémentaire, et c'est leur position qui est devenue celle de la majorité de l'école : la durée n'est que la continuation de l'existence, sans réalité propre. Le désaccord est réel, mais il ne touche pas le point central. Que la durée soit un attribut créé ou la simple existence renouvelée d'une chose contingente, elle dépend de Dieu à chaque instant.

### L'objection : produire ce qui existe déjà

Les adversaires (certains mu'tazilites, et ceux des théologiens qui faisaient du commencement la seule raison du besoin) objectent : si la chose existe, lui donner l'existence serait produire ce qui est déjà produit (tahsil al-hasil), ce qui est absurde. 'Adud al-Din al-Iji, dans al-Mawaqif (station sur l'existence et le possible), commenté par al-Sharif al-Jurjani, rapporte la réponse : l'agent ne donne pas à la chose l'existence qu'elle a eue à l'instant précédent, il lui donne l'existence de l'instant présent, qu'elle n'avait pas. Chaque instant est une nouvelle dépendance, et rien n'est produit deux fois.

### L'argument mis en forme : du besoin d'origine au besoin de durée

**Prémisse 1.** Ce qui rend une chose dépendante d'un agent est ce qui lui manque pour exister par soi.

**Prémisse 2.** Ce qui manque à une chose pour exister par soi est la nécessité de son existence ; autrement dit, elle est contingente (mumkin).

**Conclusion 1.** La raison du besoin est la contingence, non le commencement.

**Prémisse 3.** La contingence appartient à la chose en elle-même, et ne la quitte ni à son premier instant ni à ceux qui suivent.

**Conclusion 2.** Le besoin d'un agent accompagne la chose à chaque instant de son existence.

La conclusion 1 est celle que Razi défend dans le Muhassal ; la conclusion 2 en découle directement. Il faut noter que l'argument n'a pas besoin de la doctrine de l'accident qui ne dure pas deux instants : il vaut aussi pour une substance qui durerait. Les deux doctrines se renforcent, mais elles sont logiquement indépendantes, et un étudiant doit pouvoir dire laquelle il mobilise.

### Une rencontre inattendue : Ibn Sina et l'analogie du bâtisseur

La thèse de Razi a une histoire que l'on oublie : elle est d'abord celle d'Ibn Sina. Dans al-Isharat wa-l-Tanbihat (cinquième section, consacrée à la production du monde), le philosophe critique ceux qui comparent le monde à un édifice, qui resterait debout après la mort de son bâtisseur. Il répond que le bâtisseur n'est pas la cause de l'existence de l'édifice, mais seulement du mouvement des pierres ; ce qui fait tenir l'édifice, c'est la pesanteur et la solidité des matériaux, causes qui doivent elles-mêmes demeurer pour que l'édifice demeure. La cause de l'existence, conclut-il, doit être présente tant que l'effet existe.

Razi, qui a commenté les Isharat, reprend cette conclusion et l'intègre au kalam, contre ceux des mutakallimun anciens qui faisaient du commencement la seule raison du besoin. C'est un exemple instructif de la manière dont les ash'arites tardifs empruntent un argument philosophique sans en adopter la cosmologie : Ibn Sina en tirait un monde éternel, coexistant éternellement à sa cause ; Razi en tire seulement que le monde, qu'il tient pour originé, dépend de Dieu à chaque instant.

### Les mu'tazilites et la durée des accidents

Les mu'tazilites de Bassora admettaient que certains accidents durent (la couleur, la composition), tandis que d'autres ne durent pas (le mouvement, le son, la volonté). Ils pouvaient ainsi concevoir qu'une chose subsiste sans recevoir à chaque instant un acte nouveau, et c'est pourquoi l'objection de « produire ce qui existe déjà » leur paraissait décisive. La position ash'arite, qui refuse toute durée aux accidents, rend au contraire naturelle l'idée d'un don renouvelé. On voit que le désaccord sur une question de physique (les accidents durent-ils ?) commande un désaccord théologique (le monde a-t-il besoin de Dieu pour durer ?).

## Kalam & Science

### Une image extrême de la dépendance

Le lien est direct sur un plan précis. Un état quantique est l'exemple parfait d'une chose qui ne persiste pas d'elle-même : laissé seul, il se dégrade, et cette dégradation n'a pas besoin d'une cause particulière pour se produire, elle est la pente ordinaire du système. L'expérience chinoise ne le rend pas plus solide ; elle l'entretient sans relâche, en évacuant à chaque instant le désordre qui l'envahit. Ce qui dure, ici, ne dure que parce qu'on le soutient. La physique donne une image saisissante de la thèse de Razi : le besoin d'un soutien ne s'arrête pas une fois l'état préparé.

Le lien est indirect sur la nature de ce soutien. Le refroidissement laser est un mécanisme physique, une cause seconde qui prend sa place dans l'ordre institué, et nul ne prétend que l'ion refroidisseur joue le rôle que le kalam attribue à Dieu. L'argument de Razi porte sur la contingence de toute chose, y compris des objets qui paraissent stables comme une montagne, et non sur la fragilité de quelques objets particuliers. Mais l'expérience a le mérite de rendre visible, sur un cas extrême, ce que la stabilité de la montagne dissimule : persister est un fait qui réclame une raison, au même titre que commencer.

### Faire coexister : persistance physique, persistance métaphysique

La physique distingue soigneusement deux sortes de stabilité. Une pierre posée sur le sol est dans un état d'équilibre : elle y reste sans qu'on dépense rien. Un qubit protégé est dans un état stationnaire hors d'équilibre : il ne reste ce qu'il est que si un flux d'énergie et d'entropie le traverse en permanence. L'expérience de l'USTC appartient à la seconde catégorie, comme les organismes vivants. Le kalam, lui, ne distingue pas ces deux cas au niveau où il raisonne : la pierre comme le qubit sont contingents, et leur persistance réclame à chaque instant une spécification. La coexistence se fait donc par niveaux. La physique dit quels états demandent un flux de causes secondes pour se maintenir ; le kalam dit que tous, y compris ceux qui paraissent se maintenir seuls, demandent un soutien qui n'est pas une cause seconde.

### Ce que ce rapprochement ne permet pas de conclure

Il ne permet pas de dire que la décohérence quantique « prouve » la création continue : un état d'équilibre classique, parfaitement stable, illustre la contingence tout aussi bien, sans rien rendre visible. Il ne permet pas non plus d'assimiler l'action divine à un mécanisme de correction d'erreurs, qui interviendrait pour rétablir un ordre menacé : le kalam ne conçoit pas un monde qui tendrait de lui-même vers le néant et que Dieu rattraperait, mais un monde qui, à chaque instant, n'a d'existence que celle qu'il reçoit. Enfin, l'expression « le monde n'est pas une horloge remontée une fois » ne doit pas être lue comme une critique de la régularité : l'habitude divine est précisément la constance de ce don renouvelé.

### Questions pour l'étude

Premièrement : pourquoi Razi juge-t-il que faire du commencement la raison du besoin revient à placer à l'origine ce qui vient en dernier ? Reconstruisez l'ordre de priorité qu'il suppose. Deuxièmement : la thèse du besoin continu exige-t-elle la doctrine de l'accident qui ne dure pas deux instants, ou peut-elle s'en passer ? Troisièmement : en quoi l'usage que Razi fait de l'argument d'Ibn Sina diffère-t-il de celui du philosophe, et pourquoi n'en tire-t-il pas l'éternité du monde ?

## Synthèse

Un qubit laissé à lui-même s'efface, et l'on n'allonge sa vie qu'en l'entretenant à chaque instant. La physique quantique en fait une prouesse technique. Razi en avait fait une thèse sur le monde entier : ce qui n'a pas en soi de quoi exister n'a pas non plus de quoi durer.

## Pour aller plus loin

Sur la physique : Barbara M. Terhal, « Quantum error correction for quantum memories », Reviews of Modern Physics, vol. 87, 2015 ; Nissim Ofek et al., « Extending the lifetime of a quantum bit with error correction in superconducting circuits », Nature, vol. 536, 2016, pour le premier franchissement du seuil de rentabilité. Sur le kalam : Razi, Muhassal Afkar al-Mutaqaddimin wa-l-Muta'akhkhirin, avec le commentaire critique de Nasir al-Din al-Tusi (Talkhis al-Muhassal), qui discute précisément la raison du besoin ; Ibn Sina, al-Isharat wa-l-Tanbihat, cinquième section ; Taftazani, Sharh al-Maqasid, chapitre sur les preuves de l'existence du Créateur.

*Sources citées : Li, Y. et al. (Université des sciences et technologies de Chine, Université du Zhejiang), « Beating the break-even point with autonomous quantum error correction », Nature Physics, 2026, DOI 10.1038/s41567-026-03486-y (arXiv 2504.16746) ; présentation sur Phys.org, 17 novembre 2026. Pour le kalam : Muhassal Afkar al-Mutaqaddimin wa-l-Muta'akhkhirin de Fakhr al-Din al-Razi (section sur la raison du besoin d'un agent, contingence ou commencement) ; Sharh al-Maqasid de Sa'd al-Din al-Taftazani (chapitre sur les preuves de l'existence du Créateur) ; Mujarrad Maqalat al-Ash'ari d'Abu Bakr Ibn Furak (doctrine de l'accident qui ne dure pas deux instants) ; al-Irshad d'Imam al-Haramayn al-Juwayni (chapitre sur les accidents, la durée) ; al-Mawaqif de 'Adud al-Din al-Iji avec le commentaire d'al-Sharif al-Jurjani (station sur l'existence et le possible) ; P. W. Shor, Physical Review A, vol. 52, 1995 (premier code correcteur quantique) ; N. Ofek et al., Nature, vol. 536, 2016 ; Google Quantum AI, « Quantum error correction below the surface code threshold », Nature, 2025 ; B. M. Terhal, Reviews of Modern Physics, vol. 87, 2015 ; Ibn Sina, al-Isharat wa-l-Tanbihat, cinquième section (critique de l'analogie du bâtisseur) ; Nasir al-Din al-Tusi, Talkhis al-Muhassal.*
