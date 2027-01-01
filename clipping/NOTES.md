# Clipping Content Rewards : notes de fonctionnement

Compte Content Rewards : scepdefi@gmail.com (connexion par code à 6 chiffres envoyé par email, pas de mot de passe).
Comptes reliés : TikTok @sous.la.surface35, Instagram @souslasurface1min. Publication via Metricool (blogId 7503487).
Session navigateur : `/root/.cr/state.json` dans le conteneur ; copie dans le Google Drive du propriétaire
(fichier `clipping-content-rewards-session.json`). Ne jamais la mettre dans ce dépôt (il est public).

## Cycle d'un clip
1. Monter le clip (`clip.py` pour de la voix, `montage.py` pour des images de jeu), le pousser dans `clips/`.
2. Programmer sur TikTok via Metricool (lien raw GitHub), légende conforme au brief de la campagne.
3. Après publication : lien public via `getScheduledPosts`, puis dans les 30 minutes
   `cd /root/.cr && NODE_PATH=$(npm root -g) node submit.js <id campagne> "<lien TikTok>"` (copie des scripts dans `clipping/cr/`).

## Soumission : méthode à utiliser (depuis le 16 déc.)
`cd /root/.cr && NODE_PATH=$(npm root -g) node autosubmit.js <id campagne> "<début de la légende>"`
Le script demande à Content Rewards la liste des posts récents du compte (API candidate-videos), attend que le post apparaisse,
le soumet, vérifie la réponse du serveur et réessaie chaque minute pendant 24 minutes. Il affiche `OK soumis`, `OK déjà soumis` ou `ECHEC …`.
Plus besoin du lien Metricool. En cas d'ECHEC : prévenir le propriétaire tout de suite, avec le lien, tant qu'il reste du temps.
Ne jamais terminer un réveil sans avoir vu `OK`.

## Rythme voulu par le propriétaire
Un clip par heure de 9 h à 23 h (Europe/Paris), campagnes variées. La vidéo quotidienne de 18 h continue à part.

## Campagnes
| Campagne | Id | État |
|---|---|---|
| Spyro: A Realm Beyond | c984f91a-b831-4be3-a2f6-fb50def82e1c | active. Légende en anglais, `@spyro`, `#Ad` premier hashtag seul sur sa ligne, 3 hashtags de plus au maximum, son d'origine, pas de logo ni de voix IA, 5 posts max de la même vidéo. Source : /root/clips/spyro/src1080.mp4 (bande-annonce 1 min 35, Frame.io f.io/XkzdFnhf) |
| Seb clipping | d71362ee-… | rejointe, écartée (lien en bio, réponses aux messages privés) |
| GTA Clips ArthurTV | 6e9ca548-f36c-42c2-abc0-61f89b4b53ba | active (demandée par le propriétaire). TikTok seul, 1,50 $/1 000 vues, minimum 15 $ par clip. Légende : mention `@arthurtvlive`. Clips tirés uniquement de la playlist YouTube PLV__4Y8TzIQ8 (6 épisodes GTA VI de 2 à 6 h), pas de voix ni d'images IA, pas de doublon, un vrai début-milieu-fin. Téléchargement : `yt-dlp --cookies /root/.cr/yt_work.txt --js-runtimes node --download-sections "*début-fin"` (cookies YouTube fournis par le propriétaire, paquet yt-dlp-ejs installé avec son accord ; ne jamais copier ces cookies ailleurs). Repérage des moments : sous-titres automatiques (`ep1.segs.json`). Fait : épisode 1, 3 clips (poursuite à 1:17, course à pied à 1:59, coffre à 2:19). |
| Dune, Atomic Heart, Cloud Girl, Samsung, Mumford, Gurudev, Freecash | | exigent une audience États-Unis / Tier 1 : écartées pour un compte français |
| NBA France (ClipHaus, Prime Video Sport) | 214bf1e1-be34-4cb0-be20-2fff2e2c9c35 | active, la mieux adaptée. Contenu en français, 50 % de vues France et 2 000 vues minimum par post. Légende : `@primevideosportfr` + `#NBA #PrimeVideo #PrimeVideoSport #ad` + appel à l'action en français (« Retrouvez la NBA sur Prime Video. »), aussi affiché dans le clip. Interdits : paris, insultes, bagarres ou blessures en sujet, voix IA, musique ajoutée, repost brut, contexte inventé. Sources : 30 résumés de 10 min (verticaux, commentaire français) listés dans /root/clips/nba/index.tsv (API clipro.tv), brief dans /root/clips/briefs/nba.txt. Montage : `montage.py` avec `layout: full` et `cta`. Accroches tirées du commentaire transcrit (noms à corriger à la main : Wembanyama, Tatum, Castle, Spurs). Fait : résumé n°13 (Celtics-Spurs), 7 clips. |
| Reddit Reviews | 2b32d783-7b45-40ac-b7aa-127f000e09fa | possible (toute page), sources f.io/AXAPZf0j, règles strictes (flouter marques et pseudos) |

Fiches des campagnes déjà lues : `/root/.cr/camps/*.json` (26 sur 200 ; liste des ids dans `/root/.cr/ids.txt`, script `joinall.js`).

## File programmée
- 15 déc. : Spyro 01 (20 h 19, soumis), 02 (21 h, soumis), 03 (22 h), 04 (23 h).
- 16 déc. : NBA Celtics-Spurs 01 à 07 de 9 h à 15 h, NBA Spurs-Lakers 01 à 08 de 16 h à 23 h (18 h 30 au lieu de 18 h, à cause de la vidéo quotidienne). Résumés déjà utilisés : n°13, n°1, n°16 (Heat-Knicks, 4 clips). n°30 (Pacers-Knicks, 5 clips).
- À chaque réveil (heure + 4 min) : lien via getScheduledPosts, puis `node submit.js 214bf1e1-be34-4cb0-be20-2fff2e2c9c35 <lien>`.
- 16 déc., en plus : GTA 01, 02, 03 à 12 h 45, 15 h 45 et 20 h 45. Le réveil de l'heure suivante (13 h 04, 16 h 04, 21 h 04) doit aussi soumettre ce clip GTA, sur la campagne GTA.
- Règle générale à chaque réveil : soumettre tous les posts publiés depuis moins de 30 minutes, chacun sur sa campagne (reconnaissable à la mention dans la légende).

## Incidents
- 15 déc. 23 h : Spyro 04 non soumis par MA faute. Metricool affichait encore « AWAITING_CONFIRMATION » avec un identifiant provisoire (detailedStatus « Published:7719654990704281622 ») ; j'ai fabriqué le lien à partir de cet identifiant, alors que le vrai lien (publicUrl, id 7719655117753978134) n'est arrivé qu'après. La vidéo était publique. RÈGLE : n'utiliser que le champ `publicUrl` quand le statut est « PUBLISHED » ; tant qu'il n'y est pas, rappeler getScheduledPosts toutes les 2 minutes. Ne jamais construire un lien à partir de detailedStatus.
- `submit.js` attend maintenant la fin de « Submitting… » et affiche la réponse du serveur (ligne NET … /api/submission/submissions).
- 16 déc., créneaux de la demie : 12 h 30, 13 h 30, 14 h 30, 16 h 30 = Heat-Knicks 01 à 04. 17 h 30, 19 h 30, 20 h 30, 21 h 30, 22 h 30 = Pacers-Knicks 01 à 05. Journée du 16 complète (30 clips + 3 GTA). Prochaine étape : file du 17 déc.
- Langue : NBA en français (exigé : contenu FR + 50 % de vues France). GTA et Spyro en anglais.
- 17 déc. : 9 h, 10 h, 11 h, 12 h = Hawks-76ers (résumé n°7). Reste 12 h 30 à 23 h.
- 16 déc. 15 h : limite TikTok atteinte (15 posts / 24 h). Clip de 15 h perdu. Réorganisation : SLS déplacée à 18 h 10, clips du soir gardés à 21 h 05, 22 h 05, 23 h 10, 13 autres clips passés en brouillon.
- 17 déc. programmés : 09:05, 10:05, 11:05, 12:05 (Hawks-76ers), 12:35, 13:05, 13:35, 14:35 (Pistons-Celtics). Libres : 12:50, 14:05, 21:05, 22:05, 23:10 -> prendre dans les brouillons.
- 16 déc. : Replay Rush créé. GTA 02 (course à pied) à 17 h et GTA 03 (coffre) à 20 h sur Replay Rush ; les brouillons GTA sur Sous la Surface sont marqués DOUBLON (ne pas publier). Soumissions : réveils 17 h 04 et 20 h 04, campagne GTA.
- 16 déc. Replay Rush : 17:00 GTA 02, 18:05 GTA 05 (Floride), 19:05 GTA 07 (grip), 20:00 GTA 03, 21:05 GTA 08 (roue), 22:05 GTA 09 (chaîne), 23:05 GTA 06 (panneaux). 17 déc. : 17:00 GTA 04 (hydravion). Moments utilisés dans l'épisode 1 : 1:17, 1:59, 2:19, 0:26, 0:13, 0:34, 2:15, 2:51. Prochains : épisode 2 (8zcR91-807w).
- 16 déc. 17 h 30 : YouTube activé (chaîne @solaireicare4109, marque 7503487). Test : GTA 01 en Short (youtube.com/shorts/yMb3z0PIzB0), non soumissible (campagne GTA = TikTok seul). NBA : YouTube ajouté à 21:05, 22:05, 23:10 ce soir et aux 13 clips du 17 déc. (soumis par submit_all.js).
- 16 déc. 17 h 17 : GTA 01 (police, Sous la Surface TikTok, 12 h 45) = 5 655 vues en 4 h 30 : meilleur clip à ce jour. Seuil GTA : 10 000 vues (15 $).

## 16 déc., 17 h 50 : Replay Rush 17 déc. complété (matin)
- GTA 11 requins 10:05 (471482561), GTA 12 hélicoptère 11:05 (471482605), GTA 13 crocodiles 12:05 (471482648), GTA 14 course 13:05 (471482785). Tous avec commercialContentThirdParty.
- Épisode 2 utilisé : 54 s (marais), 75 s (requins), 123 s (hélicoptère), 159 s (crocodiles), 201 s (course).
- Créneaux encore vides le 17 : 14:05, 15:05, 16:05, 18:05 à 23:05.

## 16 déc., 18 h 50 : Replay Rush 17 déc., après-midi
- Épisode 2 GTA = youtube.com/watch?v=8zcR91-807w (chaîne @ArthurTVPlays ; épisodes E3 à E7 aussi en ligne).
- GTA 15 deux étoiles 14:05 (471573845), GTA 16 Corvette 15:05 (471573899), GTA 17 mort et argent perdu 16:05 (471573969). Épisode 2, de 38:30 à 42:08.
- Le 18 h 30 NBA du réveil récurrent n'existe plus (passé en brouillon le 16 à 15 h) : rien à soumettre.
- Restent vides le 17 : 18:05 à 23:05.

## 16 déc., 19 h 45 : Replay Rush 17 déc., soirée
- GTA 18 méduses 18:05 (471653109), GTA 19 voleur poli 19:05 (471653207), GTA 20 voiture-fusée 20:05 (471653258).
- Épisode 2 utilisé en plus : 1266 (téléchargé, écarté : rien d'utilisable), 2582, 3652, 4244.
- Restent vides le 17 : 21:05, 22:05, 23:05.

## 16 déc., 20 h 40 : GTA basculé sur Sous la Surface (demande du propriétaire)
- Replay Rush : 4 clips publiés, 0 vue. Sous la Surface : GTA 01 à 12 000 vues. Décision : moitié GTA / moitié NBA sur Sous la Surface, Replay Rush à 2 clips par jour.
- Ce soir SLS : 21:05 GTA roue (471735025), 22:05 NBA Indiana, 23:10 GTA chaîne en or (471735044). NBA Wemby dunk-contre et contre de Wemby passés en YouTube seul.
- 17 déc. SLS : GTA bateau 09:05, requins 11:05, pêche-hélico 12:35, crocodiles 13:05, course 14:05, deux étoiles 21:05, Corvette 23:10. NBA Maxey, Hawks, dunk Detroit, Boston demi, Brunson, Bam, Toppin passés en YouTube seul.
- 17 déc. Replay Rush : hydravion 17:00 et voiture-fusée 20:05 seulement ; panneaux, argent perdu, méduses, voleur poli en brouillon (réserve).

## 16 déc., 20 h 47 : Replay Rush 17 déc. complet
- GTA 21 tonneau en avion 21:05 (471744657), GTA 22 saut raté 22:05 (471744701), GTA 23 jet-ski 23:05 (471744748).
- Épisode 2 utilisé en plus : 1916, 5482, 11426.
- Le 17 déc. Replay Rush a ses 14 créneaux (9:05 à 23:05). Prochaine étape : grille du 18 (heures US), à partir de l'épisode 3 (ncSPywrEi8M).

## 16 déc., 21 h 50 : Replay Rush 18 déc. commencé (épisode 3)
- Épisode 3 = youtube.com/watch?v=ncSPywrEi8M, sous-titres dans /root/clips/gta/ep3.segs.json.
- GTA 24 hélico + alligator 14:05 (471827130), GTA 25 évasion 1 % 15:05 (471827198), GTA 26 camionnette de plombier 16:05 (471827248).
- Épisode 3 utilisé : 7020-7078, 7248-7312, 7384-7444 s.
- Attention : le caractère % casse le titre à l'écran (drawtext) ; écrire « PERCENT ».

## 16 déc., 22 h 48 : Replay Rush 18 déc. (suite)
- GTA 27 si près du but 17:05 (471896677), GTA 28 PNJ aimbot 18:05 (471896742), GTA 29 trois étoiles 19:05 (471896800).
- Épisode 3 utilisé en plus : 6916-6985, 11398-11447, 11598-11670.
- 22 h 05 : NBA Indiana-Knicks soumis sur TikTok + Short YouTube _Ui5bAP70gs soumis par lien (201).

## 16 déc., 23 h 15 : bilan et mise en conformité avec la nouvelle répartition
- J'avais programmé à 20 h 46 et 21 h 49 des clips Replay Rush sans voir la décision de 20 h 40 (autre session). Passés en brouillon (réserve) : 17 déc. 21:05, 22:05, 23:05 ; 18 déc. 15:05, 16:05, 17:05, 18:05. Restent Replay Rush 17 déc. 17:00 + 20:05, 18 déc. 14:05 + 19:05.
- 23 h 10 : GTA bijoux (TikTok Sous la Surface) soumis ; Short NBA Uoy0dEl_hyk soumis par lien (201).
- Content Rewards : 22 soumissions, toutes « pending », 0 validée, 0 refusée. GTA 01 (TikTok Sous la Surface, 12 h 45) = 16 006 vues, au-dessus du seuil GTA de 10 000 (≈ 24 $ si validé à 1,50 $/1 000). NBA : 48 à 249 vues par clip (seuil 2 000). Replay Rush : 0 vue sur 5 clips. Spyro : 239, 259, 950 vues.

## 16 déc., 23 h 36 : Sous la Surface 18 déc., créneaux GTA
- Pris dans la réserve Replay Rush (ces brouillons Replay Rush sont désormais des doublons, ne jamais les publier) : 09:05 PNJ aimbot (471954396), 11:05 camionnette de plombier (471954421), 12:35 argent perdu (471954446), 13:05 évasion 1 percent (471954459), 14:05 méduses (471954481), 21:05 voleur poli (471954500), 23:10 tonneau en avion (471954515).
- Réserve restante : panneaux, saut raté, jet-ski, si près du but.
- Reste à faire le 18 : les 6 créneaux NBA (nouveau résumé).
- Le propriétaire avait promu (pub TikTok payante, ~10 €) le clip GTA 01 à 16 000 vues sans connaître la règle. Briefs NBA et Spyro : promotion payante interdite (bannissement Spyro). Brief GTA : muet, mais conditions générales 12.2. Ne jamais promouvoir sans accord écrit du support.

## 17 déc., 0 h 45 : Sous la Surface 18 déc. complet
- NBA résumé n°26 (Toronto-Detroit, NBA Cup) utilisé : 6 clips, TikTok + Short YouTube, 10:05 (472030503), 12:05 (472030597), 12:50 (472030628), 13:35 (472030695), 14:35 (472030742), 22:05 (472030817). Plan dans /root/clips/nba/p26.json.
- Scores vérifiés à l'image : égalisation 95-95 à 1:58 du 4e quart ; Toronto repasse devant 103-102 en fin de match. Issue finale non vérifiée, donc pas utilisée.
- Résumés NBA utilisés : 13, 1, 16, 30, 7, 8, 26. Suivant : 20 (Portland-Memphis).

## 17 déc., 3 h : grille du 19 déc. complète
- Sous la Surface 19 déc. : GTA 09:05 deux étoiles pour rien (nouveau), 11:05 saut raté (réserve), 12:35 vol de la Futo (nouveau), 13:05 jet-ski (réserve), 14:05 Vice City à l'horizon (nouveau), 21:05 si près du but (réserve), 23:10 voiture de livraison (nouveau). NBA (TikTok + Short) : 10:05 Coward, 12:05 il reste en l'air, 12:50 Avdija, 13:35 Spencer à 3 points, 14:35 Spurs-Lakers dernier tir (ancien brouillon du 16), 22:05 Spencer sur une jambe.
- Replay Rush 19 déc. : 14:05 panneaux (réserve), 19:05 700 quid de réparations (nouveau).
- NBA résumé n°20 (Memphis à Portland, quart de finale NBA Cup) : 5 clips, scores vérifiés à l'image ; clip step back de Ty Jerome écarté (score incohérent avec le commentaire).
- Épisode 3 utilisé en plus : 4676, 5882, 9958, 10850, 10926.
- Réserve GTA vide. Brouillons NBA Sous la Surface restants : Castle connexion, Wemby insiste, Par-dessus, Dunk Indiana, Brunson-Towns.
- Résumés NBA utilisés : 13, 1, 16, 30, 7, 8, 26, 20.

## 17 déc., 9 h 15 : grille GTA du 20 déc.
- Épisode 4 GTA = youtube.com/watch?v=-cvyXSLgIYY (ep4.segs.json). Utilisé : 176, 1993, 2448, 2756, 5583, 6058, 6538, 6600. Épisode 3 : 4222 (réglage course de boue).
- Sous la Surface 20 déc. GTA : 09:05 manœuvre des flics, 11:05 moto-cross raté, 12:35 « monte dans la voiture, Jason », 13:05 crasher moins, 14:05 2 étoiles avec le sniper, 21:05 recherché dans le port, 23:10 réglage course de boue.
- Replay Rush 20 déc. : 14:05 capot perdu, 19:05 escalade.
- À faire : NBA du 20 (10:05, 12:05, 12:50, 13:35, 14:35, 22:05) depuis un résumé non utilisé (25 Spurs-Warriors, 24, 23…).
- Soumissions du 17 : chaîne de réveils (9:12, 10:12… 23:17). 9:05 GTA marais soumis (201).

## 17 déc., 9 h 25 : grille du 20 déc. complète
- NBA résumé n°25 (Warriors à San Antonio, NBA Cup, 123-85 vérifié à l'image) : 10:05 Wemby passeur (12-0), 12:05 coast-to-coast Vassell, 12:50 Bassey, 13:35 5e 3 points de Castle (79→82), 14:35 flotteur de Castle (84→86), 22:05 victoire de 38 points. TikTok + Short YouTube.
- Résumés NBA utilisés : 13, 1, 16, 30, 7, 8, 26, 20, 25.

## 18 déc., 1 h : GTA du 21 déc.
- Épisode 5 = Rz4LBkjlOpo (ep5.segs.json). Utilisé : 320, 1499, 5276, 6478, 7320 (ep5_775 écarté : insulte raciale dans l'audio ; ep5_1673 écarté). Épisode 4 utilisé en plus : 895, 1136, 3598, 5700.
- Sous la Surface 21 déc. GTA : 09:05 3 étoiles, 11:05 course moto, 12:35 bagarre 1 étoile, 13:05 sauvetage sur le pont, 14:05 Bandito, 21:05 sauvé du croco, 23:10 attaqué par un gang. Replay Rush : 14:05 tenue moquée, 19:05 croco et bateau.
- Reste : NBA du 21 (6 créneaux).
- Chaîne de soumissions du 18 programmée (9:12).

## 18 déc., 2 h 45 : grille du 21 déc. complète
- NBA résumé n°3 (Rockets à Denver, NBA Cup, 133-121 vérifié) : 10:05 Jokic passeur, 12:05 festival de Sengun, 13:35 Sengun bulldozer, 14:35 vol décisif de Braun (115-120), 22:05 Jokic 26 pts 11 passes. 12:50 : ancien brouillon « connexion Castle-Wembanyama ». Clip VanVleet-Thompson écarté (joueurs non vérifiables à l'image).
- Résumés NBA utilisés : 13, 1, 16, 30, 7, 8, 26, 20, 25, 3.
- Grilles complètes jusqu'au 21 déc.

## 19 déc., 1 h : GTA du 22 déc.
- Épisode 6 = HEysxOAhcw4 (ep6.segs.json). Utilisé : 1982, 2159, 2215, 2656, 7229, 7439, 8150, 8401, 9891.
- Sous la Surface 22 déc. GTA : 09:05 hélico et police, 11:05 deuxième à la course, 12:35 agression ratée, 13:05 barrages, 14:05 Growler, 21:05 direction cassée, 23:10 véhicule volé. Replay Rush : 14:05 trop rapide, 19:05 les flics restent.
- Reste : NBA du 22 (6 créneaux). Chaîne de soumissions du 19 programmée (9:12).
- Replay Rush progresse (1 180 / 646 / 594 vues) plus que les GTA de Sous la Surface (279 max) au 18 déc.

## 19 déc., 2 h 45 : grille du 22 déc. complète
- NBA résumé n°17 (Spurs à Memphis, demi-finale NBA Cup, 109-91 vérifié ; Wembanyama 33 pts vérifié à l'écran) : 10:05 Wemby 17 pts en 6 min (25-13), 12:05 la domination, 12:50 gros shoot de Vassell, 13:35 interception de Vassell (46-48), 14:35 premier contre de Wemby, 22:05 Spurs en finale.
- Attention : clip 01 = 55,9 Mo (avertissement GitHub > 50 Mo). Pour les longs clips NBA (> 40 s), ajouter crf 23 / maxrate 9M.
- Résumés NBA utilisés : 13, 1, 16, 30, 7, 8, 26, 20, 25, 3, 17.

## 20 déc., 1 h 25 : diversification, grille du 23 déc. complète
- Dune Awakening (Replay Rush) : dune-01 à dune-10 programmés 20-22 déc. (19 déc. 17 h) ; dune-11 à 16 faits cette nuit. Sources : /root/clips/dune.
- Épisode 7 GTA = pw09rh5YDtc (ep7.segs.json, ep7.txt). Utilisé : 385, 462, 500, 950, 1250, 1315, 1408, 1935, 2020, 2120, 2238, 2740, 3050, 3410, 3980, 4495, 4555 (tous). Écartés : fracking (homme qui brûle), Halifax nu (6300-7000).
- NBA résumé n°5 (Spurs à Dallas, quart de finale NBA Cup ; 34-33 fin du 1er QT, 73-61, 108-108 vérifiés à l'image). Issue finale non vérifiée, pas utilisée. Résumés utilisés : 13, 1, 16, 30, 7, 8, 26, 20, 25, 3, 17, 5 (6 = même match que 5).
- Sous la Surface 23 déc. : GTA 09:05 auto-stoppeur, 11:05 de 6e à 1er, 12:35 photo sur le pont, 13:05 trois étoiles pour 6K, 14:05 braquage propre, 21:05 tout ça pour 2 étoiles, 23:10 doucement mais sûrement ; NBA (TikTok + Short) 10:05 Gafford, 12:05 Flagg au buzzer, 14:35 Wemby à 3 pts, 22:05 108 partout ; CoD 12:50 site secret, 13:35 chambre forte (pas de 3e clip CoD : NBA garde 14:35).
- Replay Rush 22 déc. ajoutés : 17:05 dune-16 zone de glace, 23:05 GTA 78. Replay Rush 23 déc. (14 créneaux) : 14:05 GTA 62, 15:05 dune-11, 16:05 GTA 63, 17:05 dune-13, 18:05 GTA 66, 19:05 GTA 68, 20:05 dune-12, 21:05 GTA 69, 22:05 dune-14, 23:05 GTA 70, 24 déc. 00:05 GTA 72, 01:05 dune-15, 02:05 GTA 74, 03:05 GTA 75.
- CoD : Drive toujours bloqué (quota Google) à 1 h. Réserve vide en GTA ep7 et Dune (toutes les sources Dune utiles employées, reste « Landsraad Explained » 7 min et FCDA accolades).

## 21 déc., 1 h 40 : grille du 24 déc. complète + nouvelle campagne MCOC
- Sources vérifiées : pas d'épisode 8 ArthurTV (dernier : E7, absent de la playlist de la campagne mais sur la chaîne) ; Dropbox Dune inchangé ; Drive CoD toujours bloqué.
- Campagnes rejointes : **Marvel Contest of Champions** (BloxClips, a6a8334d-0430-4f01-bf53-cc6abef7068d, 2 $/1 000, min 2 $, ~2 000 $ restants) pour Replay Rush.
  Règles : anglais, compte gaming, uniquement les vidéos de footage.bloxclips.com/mcoc-campaign (JSON : files.bloxclips.com/camp/mcoc-campaign.json, fichiers sur files.bloxclips.com/o/...), reposts autorisés avec notre propre accroche à l'écran, « MCOC » + #mcoc ou #marvelcontestofchampions, ne pas taguer @marvelchampions, son d'origine, pas de PvP, pas d'insulte, 15 s mini. 18 clips faits (clips/mcoc-01 à 18), submit_all les reconnaît (#mcoc).
  Aussi rejointe mais NON utilisée : Reach TFUE Fortnite (cf35a4d1) — son brief interdit les montages et légendes faits par IA : à ne pas utiliser.
- Épisode 2 GTA utilisé en plus : 13310, 13765, 14115, 15425, 15695, 16235, 19795, 20645, 20735, 20865, 21270, 21405, 21900, 21995, 22435 (gta-79 à 95 ; 92 en réserve). Reste de l'épisode 2 avant 12500 et l'épisode 3 pour la suite.
- NBA résumé n°2 (Pacers à Philadelphie ; 10-7, 56-55, 82-73, 102-111 vérifiés) : 4 clips. Résumés utilisés : 13, 1, 16, 30, 7, 8, 26, 20, 25, 3, 17, 5, 2.
- Dune 17-20 faits (Landsraad, accolades) : sources Dune épuisées.
- 24 déc. Sous la Surface : GTA 09:05, 11:05, 12:35, 12:50, 13:05, 13:35, 14:05, 21:05, 23:10 ; NBA 10:05, 12:05, 14:35, 22:05.
  Replay Rush : 14:05 GTA, 15:05 Dune, 16:05 MCOC, 17:05 GTA, 18:05 MCOC, 19:05 GTA, 20:05 Dune, 21:05 MCOC, 22:05 GTA, 23:05 Dune, 25 déc. 00:05 MCOC, 01:05 GTA, 02:05 Dune, 03:05 MCOC.
- Stock restant : MCOC 13 clips (01, 05, 06, 08, 09, 10, 12, 13, 14, 15, 16, 17, 18), GTA 92.

## 22 déc., 1 h 10 : grille du 25 déc. faite
- Sources : rien de neuf (pas d'épisode 8 ArthurTV ; MCOC json du 18 déc., 31 fichiers ; Dune inchangé ; Drive CoD bloqué).
- Sous la Surface 25 déc. (12 clips + vidéo de 18 h ; 22:05 laissé vide faute de 4e clip NBA vérifiable) : GTA 09:05 gaufres, 11:05 mauvais saut, 12:35 la banque dit non, 12:50 GTA 92, 13:05 Lucia libre, 13:35 voleuse naturelle, 14:05 masques, 21:05 arrivée trop rapide, 23:10 survécu ; NBA 10:05 Pritchard au buzzer (32-23), 12:05 Tatum au buzzer (62-45), 14:35 +20 (65-45).
- NBA résumé n°10 (Celtics à Atlanta, demi-finale NBA Cup). Résumés utilisés : 13, 1, 16, 30, 7, 8, 26, 20, 25, 3, 17, 5, 2, 10 (11 et 12 = même match).
- Replay Rush 25 déc. : 13 MCOC (14:05 → 26 déc. 02:05). 03:05 vide.
- GTA utilisés : ép. 2 335, 5930, 8035, 11145 ; ép. 3 1590, 2460, 6150, 12540 (gta-96 à 103). Écartés (drogue, vulgarité, peu d'action) : ep2_3985, ep3_1160, 2005, 9300, 13085.
- **STOCK VIDE après le 25 déc.** (MCOC épuisé, GTA ép. 2-3 restants surtout dialogues). Réveil du 23 déc. : rejoindre AU MOINS une nouvelle campagne conforme (jeux vidéo, anglais pour Replay Rush ; ou campagne française/sport pour Sous la Surface) avant de faire la grille du 26.

## 23 déc., 1 h 45 : nouvelle campagne CoD DMZ, Replay Rush du 26 déc. complet
- Sources vérifiées : pas d'épisode 8 ArthurTV (dernier E7) ; NBA : résumés 19 (Hawks-Pistons) et 30 (Pacers-Knicks) jamais utilisés, téléchargés (h19.mp4, h30.mp4).
- Campagne rejointe : **Call of Duty MW4 DMZ** (Clipping Culture, a3402d4f, anglais, 2 $/1 000, 11 500 $ restants) pour Replay Rush. Règles dans BOUCLE.md.
  Le dossier MediaSilo du brief ne s'ouvre pas d'ici : footage pris sur la chaîne YouTube officielle Call of Duty (6 bandes-annonces DMZ : SV5vKAAkQkQ,
  ivVCmP9I_Lo, 3SDjdkTp4HI, DLGc9WYbIyE, bIqyYMTN0aA, jJ35S0s1Gtw), narration vérifiée sans gros mot. 16 clips (dmz-01 à 16, commit 7c2b58b).
- Replay Rush : 26 déc. 03:05 dmz-01 (trou comblé) ; 26 déc. 14:05 → 27 déc. 02:05 : dmz 04, 08, 02, 13, 03, 10, 05, 15, 09, 12, 06, 16, 07. 27 déc. 03:05 vide. Réserve : dmz-11, dmz-14.
- **Reste à faire** : Sous la Surface 26 déc. (13 créneaux) et 25 déc. 22:05. Prévu : NBA résumé 19 (4 clips + 1 pour le 25 à 22:05), NBA résumé 30, GTA ép. 1-3 restants.
- Chaîne de soumissions du 23 déc. programmée (09:12 → 24 déc. 03:12), avec le mapping DMZ.

## 23 déc., 15 h 20 : campagne Dune FERMÉE aux soumissions
- Clip Farm a fermé Dune Awakening Wave 2 aux nouveaux clips (« Submissions closed » ; les clips déjà soumis restent examinés et continuent de compter). Le Dune de 15:05 (Replay Rush) n'a pas pu être soumis.
- Replay Rush 23 déc. 17:05 : Dune remplacé par dmz-11 (backpack). Posts Dune restants (non payés, gardés comme simple contenu en attendant mieux) : 23 déc. 20:05, 22:05 ; 24 déc. 01:05, 15:05, 20:05, 23:05 ; 25 déc. 02:05. À REMPLACER par des clips de campagnes payantes dès que possible (boucle de 0 h 34).
- ATTENTION doublons : dmz-13 (facility) et dmz-14 (vault) viennent de la même bande-annonce que cod-01 (site secret) et cod-02 (chambre forte) publiés sur Sous la Surface : NE JAMAIS les publier. dmz-13 du 26 déc. 17:05 passé en brouillon : créneau Replay Rush 26 déc. 17:05 à remplir.
- Pour les prochains clips DMZ : vérifier qu'aucune vidéo source n'a déjà servi pour CoD FR (Drive du brief FR = mêmes bandes-annonces officielles en VF).

## 24 déc., 1 h 30 : nouvelle campagne SEGA STRANGER THAN HEAVEN, Replay Rush rempli jusqu'au 28 déc. 03:05
- Sources : pas d'E8 ArthurTV ; MCOC json reconstruit le 22 déc. (31 fichiers, rien de neuf) ; chaîne Call of Duty : rien de neuf côté DMZ (doc « From The Ward Ep. 7 » 5VVW6Z6fZcY possible).
- Campagnes rejointes : SEGA STH Prologue Demo (a41d2260, utilisée) et SEGA STH Minami Story Trailer (aa0b3e29, non utilisée). Règles dans BOUCLE.md.
- 22 clips sth faits, 21 gardés (sth-21 écarté : gros mots ; sth-08 en réserve). Commit 86c9dc0.
- Replay Rush : Dune non payés remplacés par STH : 24 déc. 15:05 sth-01, 20:05 sth-09, 23:05 sth-05 ; 25 déc. 02:05 sth-12. 26 déc. 17:05 sth-02. 27 déc. 03:05 sth-10.
  27 déc. 14:05 → 28 déc. 03:05 : sth 03, 14, 07, 16, 04, 13, 18, 06, 15, 19, 11, 20, 22, 17. Reste Dune non payé : aucun.
- Soumission STH : marqueur @sth_game (submit_all.js à jour).
- Reste : grille Sous la Surface du 26 déc. + 25 déc. 22:05 (NBA 19/30 + GTA), puis Sous la Surface 27 déc.
- 24 déc. 1 h 50 : NBA résumé n°19 (Hawks-Pistons, Atlanta gagne 107-97 vérifié à l'image ; ATTENTION scorebug : DET à gauche, ATL à droite). 5 clips nba-atl-det-01 à 05 (commit def09f6) :
  25 déc. 22:05 (01), 26 déc. 10:05 (02), 12:05 (03), 14:35 (04), 22:05 (05). TikTok + Short. Résumés utilisés : 13, 1, 16, 30, 7, 8, 26, 20, 25, 3, 17, 5, 2, 10, 19 → TOUS les matchs de l'index sont utilisés (27 = 19).
- RESTE Sous la Surface 26 déc. : 9 créneaux GTA/autre (09:05, 11:05, 12:35, 12:50, 13:05, 13:35, 14:05, 21:05, 23:10) + toute la journée du 27.
  À faire à la boucle du 25 déc. 0 h 34 : GTA (ép. 1-3 restants, ou épisode 8 s'il sort), relancer clipro.js pour de nouveaux résumés NBA, chercher une campagne FRANÇAISE (ou compatible Sous la Surface) avec du footage fourni.

## 25 déc., 2 h 15 : Sous la Surface 26 déc. complet, 27 déc. à 8/13
- Sources : NBA : la page Notion du brief ne montre aucun nouveau résumé (9 liens, tous déjà connus) ; pas d'E8 ArthurTV.
- GTA ép. 2 (segments déjà téléchargés, jamais utilisés) : gta-104 à 111 (7400, 2386, 4540, 9580, 2310, 12100, 2460, 3280). Commit 9610928.
- GTA ép. 6 (HEysxOAhcw4) nouveaux : 1080, 1440, 1800, 2430, 8820, 9630, 10350, 10710, 10890 → gta-112 à 120. Commit 6d4f2fc. Écartés : 2970 (tuerie), 3150 (chien), 10530, 11070 (violence), 3960 (drogue).
- Sous la Surface 26 déc. : 09:05 104, 11:05 105, 12:35 106, 12:50 107, 13:05 108, 13:35 109, 14:05 110, 21:05 111, 23:10 115 (+ NBA 10:05, 12:05, 14:35, 22:05) → COMPLET.
- Sous la Surface 27 déc. : 09:05 112, 11:05 114, 12:35 116, 13:05 117, 13:35 113, 14:05 118, 21:05 119, 23:10 120. VIDES : 10:05, 12:05, 12:50, 14:35, 22:05.
- Reste en GTA ép. 6 : beaucoup de moments non utilisés (épisode de 3 h 30) ; ép. 5 aussi (9 utilisés sur 2 h 45). Repérage : mots-clés dans epN.segs.json, fenêtres de 90 s, exclure les moments listés ici.
- Pendant les rendus, les soumissions Playwright peuvent dépasser le délai : mettre clip.py/ffmpeg en pause (kill -STOP) pendant la soumission.

## 26 déc., 0 h 34 : Sous la Surface 27 et 28 déc. complets, Replay Rush rempli jusqu'au 29 déc. 03:05
- Bilan 25 déc. 23:17 : 246 soumissions, toutes « pending » (0 validée, 0 refusée), ~44 400 vues cumulées. ArthurTV : toujours pas de réponse.
- subs.js écrit subs.json dans le scratchpad (pas dans /root/.cr) : copier après coup.
- Campagnes : scan de 224 campagnes, aucune nouvelle campagne française avec footage (seule nouveauté « FR » : Content Rewards Talking-Head UGC, hors sujet). Rien rejoint.
- GTA ép. 5 (Rz4LBkjlOpo) nouveaux : 9360, 4800, 8730, 6900, 5490, 6180, 9750, 8520, 7740, 150, 3240, 7470. Ép. 6 nouveaux : 11220, 3390, 10110, 9270, 5700, 5490, 9480.
  Écartés : ep6_6060 (insulte raciale), ep6_6960 (drogue), ep6_4530 (rien), ep6_5190, 6270, 8970, 11850 (non téléchargés : contenu). → gta-121 à 139.
- STH : sth-23 à 35 (nouvelles fenêtres des mêmes vidéos Frame.io), transcription vérifiée (audio japonais, aucun juron). Réserve STH : aucune (sth-08 utilisé).
- Sous la Surface 27 déc. : 10:05 121, 12:05 125, 12:50 126, 14:35 124, 22:05 122 → COMPLET.
- Sous la Surface 28 déc. : 09:05 129, 10:05 138, 11:05 127, 12:05 131, 12:35 123, 12:50 132, 13:05 128, 13:35 133, 14:05 135, 14:35 130, 21:05 134, 22:05 139, 23:10 136 → COMPLET (pas de NBA : aucun nouveau résumé). Réserve : gta-137.
- Replay Rush 28 déc. 14:05 → 29 déc. 03:05 : sth 23, 27, 25, 30, 33, 24, 28, 26, 31, 34, 29, 32, 35, 08 → COMPLET.
- Prochaine boucle (27 déc. 0 h 34) : SLS 29 déc. et RR 29 déc. 14:05 → 30 déc. 03:05. Stock STH épuisé côté fenêtres évidentes (reste : Reunite_With_Orpheus 0-120, Beigoma 0-35, Knife game 0-35, fight 80-105) ; envisager DMZ (nouvelles bandes-annonces officielles) ou une nouvelle campagne jeu vidéo pour Replay Rush. GTA ép. 5/6 : encore des moments (scanner segs.json).
- Les boucles d'attente `while pgrep -f ...` dans un `bash -c` se détectent elles-mêmes : lancer les rendus directement.

## 26 déc., 3 h 15 : campagne CoD DMZ EN PAUSE (budget épuisé)
- « Out of budget since Dec 26 » : le DMZ de Replay Rush 26 déc. 03:05 n'a pas pu être soumis (bouton désactivé). Ne plus publier de DMZ tant que la campagne n'est pas relancée.
- Les 12 posts DMZ du 26 déc. 14:05 → 27 déc. 02:05 remplacés (updateScheduledPost) par sth 36, 40, 38, 41, 45, 42, 46, 43, 47, 44, 48, 49 (commit 5b1f80f). Écartés : sth-37 (« dipshits »), sth-39 (« shit »).
- MCOC presque plein (164 $ restants) : plus de MCOC à prévoir. Actives : GTA, NBA, SEGA STH.
- Fenêtres STH restantes : quasi rien (NK 40-60, 100-120 ; WS 140-150). Pour Replay Rush 29 déc. : trouver une NOUVELLE campagne jeu vidéo anglophone (ou du nouveau footage STH / Minami aa0b3e29).

## 27 déc., 0 h 34 : SLS 29 déc. (12/13), RR 29 déc. (9/14), campagnes Minami et Foltyn
- Chaîne de soumissions du 27 déc. programmée (09:12 → 28 déc. 03:12).
- Campagne **SEGA STH Minami Story Trailer** (aa0b3e29-0080-42c8-9e0d-a1cce1d3a738, déjà rejointe, 36 774 $ restants, 2,40 $/1 000 vues US/CA) désormais UTILISÉE.
  Footage : bande-annonce officielle SEGA « Act 3: Minami Story Trailer » (YouTube d8Vvxufpbp0, /root/clips/minami/minami.mp4, 197 s, audio japonais).
  Légende EXACTE : « Pre-order or Wishlist STRANGER THAN HEAVEN now for XBOX Series/Game Pass/Cloud/PC PlayStation 5 or Steam and play on January 15th. » + @sth_game + #Ad (+ #StrangerThanHeaven #SEGA #RGG). Logo STH à l'écran. 
  Soumission : marqueur « Pre-order or Wishlist » → aa0b3e29 (à tester AVANT @sth_game ; submit_all.js à jour).
  Clips min-01 à min-07 (tout le trailer utilisé, pas d'autre footage Minami).
- Rejoint aussi **GTA 6 x Foltyn** (Clipping Hall of Fame, 9e1b1db7-348a-4818-897e-3baf9590a71e, 1,50 $/1 000 TikTok, min 30 $, « Any GTA 6 Content from Foltyn »). NON UTILISÉ : le brief Google Doc (1Ty8QZVEyLbMRrT0X9doqrSs2DLACPbEEa3GGtRdsYzo) n'a pas pu être lu d'ici (lecture bloquée) → règles de légende inconnues ; ne rien publier tant que le propriétaire ne l'a pas transmis.
- Autres pistes vues (non rejointes) : Caylus GTA 6 (f7ccafae, mêmes conditions/brief), Bloxi Elliot (a849c31f) et SSundee (210d2118) Roblox. CoD FR (18496202) a encore 3 296 $ : utilisable sur SLS SANS reprendre les bandes-annonces déjà publiées sur Replay Rush (DMZ).
- GTA nouveaux : ép. 6 11700, 12360, 120, 11490, 7680, 4110, 4770 ; ép. 5 4410, 4980, 9090, 1050 → gta-140 à 150. Écartés : ep6_5910 (rien), ep6_12690 (f-word, rien), ep5_2400 (« terroriste »), ep5_5760, ep5_3390 et ep5_6630 (pub caritative/dialogue).
- SLS 29 déc. : 09:05 142, 10:05 144, 11:05 140, 12:05 145, 12:35 141, 13:05 143, 13:35 148, 14:05 137, 14:35 147, 21:05 150, 22:05 146, 23:10 149. VIDE : 12:50.
- RR 29 déc. : 14:05 min-01, 15:05 sth-50, 16:05 min-02, 17:05 min-03, 18:05 sth-51, 19:05 min-04, 20:05 min-05, 21:05 min-06, 22:05 min-07. VIDES : 23:05, 00:05, 01:05, 02:05, 03:05.
- Stock STH Prologue : épuisé (sth-37/39 gros mots). Prochaine boucle : RR 30 déc. entier + 5 trous du 29 → il faut une nouvelle source (Foltyn si brief reçu, ou une autre campagne jeu vidéo dont le brief est lisible sur la page Content Rewards).

## 28 déc., 0 h 34 : nouvelle campagne LoL x Coinbase, SLS 30 déc. (10/13), RR 29-30 déc.
- Chaîne de soumissions du 28 déc. programmée (09:12 → 29 déc. 03:12).
- Campagne rejointe : **COINBASE x LEAGUE OF LEGENDS - Mundo Dodgeball** (ClipHaus, 736e22e1-bc63-4ff7-b6d2-679db5414744, 1 $/1 000 vues, min 1,50 $, max 150 $, budget ~9 760 $).
  Brief (Notion, lisible) : footage UNIQUEMENT du dossier Dropbox de la campagne (/root/clips/lol/src, 27 vidéos : 2 parties Mundo Dodgeball, récap Coinbase, « sub drops » de streamers pendant les Worlds) ; garder le branding Coinbase visible ; 9:16 ; ≥ 7 s ; pas de conseil financier ni de promesse crypto ; rester sur LoL.
  Légende : « #ad » EN TÊTE + @coinbase + #coinbase + la phrase exacte « League of Legends Mundo Dodgeball Coinbase Dr. Mundo LoL ». Le brief demande aussi un géotag ville/région : impossible via Metricool sur TikTok (risque de refus, signalé au propriétaire). Audience visée : ≥ 40 % US.
  Soumission : marqueur @coinbase → 736e22e1 (submit_all.js à jour).
  Clips lol-01 à lol-14 (commit 2fa7dd4) ; transcriptions vérifiées (pas de gros mots). Restant non utilisé dans le dossier : vidéos 2, 3, 4, 5, 6, 7, 10, 11, 12, 13, 15, 17, 19, 20, 21, 23, 24, 25 (voir src/).
- RR : 29 déc. 23:05 lol-01, 30 déc. 00:05 lol-07, 01:05 lol-09, 02:05 lol-12, 03:05 lol-13 ; 30 déc. 14:05 lol-02, 15:05 lol-05, 16:05 lol-08, 17:05 lol-03, 18:05 lol-11, 19:05 lol-06, 20:05 lol-04, 21:05 lol-10, 22:05 lol-14. VIDES : 30 déc. 23:05 → 31 déc. 03:05.
- GTA nouveaux : ép. 1 (-cANokMgpBc) 9990 ; ép. 2 10200, 11940, 12720 ; ép. 3 12870, 13590, 4980, 5310 ; ép. 4 7470, 510 → gta-151 à 160. Écartés : ep1_11220, ep1_2910 (bavardage), ep2_15060 (propos déplacés), ep4_6750 (remarque ethnique).
- SLS 30 déc. : 09:05 151, 10:05 153, 11:05 152, 12:05 155, 12:35 156, 13:05 157, 14:05 158, 21:05 159, 22:05 154, 23:10 160. VIDES : 30 déc. 12:50, 13:35, 14:35 ; 29 déc. 12:50.
- Stock GTA ArthurTV : presque épuisé (ép. 1-7 très exploités). Pistes : nouvel épisode ArthurTV (E8 ?), campagne CoD FR (18496202, 3 296 $) pour SLS avec des extraits NON publiés sur Replay Rush, Caylus GTA 6 (même brief illisible que Foltyn).

## 29 déc., 0 h 34 : SLS 31 déc. complet + trous, RR 30-31 déc. (LoL 15-28)
- Chaîne de soumissions du 29 déc. programmée (09:12 → 30 déc. 03:12). subs.js écrit subs.json directement dans /root/.cr (ne pas recopier celui du scratchpad). Bilan 28 déc. 23:17 : 330 soumissions, toutes pending, ~49 800 vues.
- Pas d'épisode 8 ArthurTV (dernier : E7 pw09rh5YDtc). Nouvelles fenêtres GTA ép. 1-7 → gta-161 à 177 (commit 7671e94) : ep1 480, 10530 ; ep2 21630 (37-90), 20280, 17430 (30-81) ; ep3 11100, 11730, 11880 (47-90) ; ep4 8070 (53-90), 2580, 2310 ; ep5 1950 ; ep6 1230 ; ep7 7410, 2490, 5250, 4200. Fenêtres vérifiées sans gros mots (r31.py --check).
  Écartés : ep1_4110 (« horny »), ep3_2130 et ep5_3120 (faibles), ep6_8700 (f-word / meurtres), ep7_6300 (f-words).
- SLS : 29 déc. 12:50 161 ; 30 déc. 12:50 163, 13:35 162, 14:35 165 ; 31 déc. 09:05 166, 10:05 164, 11:05 167, 12:05 168, 12:35 169, 12:50 170, 13:05 171, 13:35 172, 14:05 173, 14:35 174, 21:05 175, 22:05 176, 23:10 177 → COMPLET jusqu'au 31 déc.
- LoL : 14 nouveaux clips lol-15 à 28 (commit 8798afe), un par vidéo restante du dossier (20261107 coupé en deux). Doublons de footage : les 2 fichiers « 20261012_*_portrait » = mêmes vidéos qu'Alois Final/Winning → on a pris seulement les versions portrait. Écartés : IMG_2591.MOV (0,2 s), Alois Check-In (f-words), humzh_sub (« bitch », « shit »), HumzH banter (« plus d'un Bitcoin » : promesse crypto interdite par le brief). Coupés : Kiittwy 0-16,5 (f-word après), Solarbacca 0-21 (« shit » après).
- RR : 30 déc. 23:05 lol-17 ; 31 déc. 00:05 lol-19, 01:05 lol-15, 02:05 lol-21, 03:05 lol-24 ; 31 déc. 14:05 lol-18, 15:05 lol-16, 16:05 lol-20, 17:05 lol-22, 18:05 lol-23, 19:05 lol-25, 20:05 lol-26, 21:05 lol-27, 22:05 lol-28. VIDES : 31 déc. 23:05 → 1er janv. 03:05 (5 créneaux).
- Dossier LoL ÉPUISÉ (toutes les vidéos utilisées). Stock GTA ArthurTV : il reste peu de fenêtres propres (scan31.py). Prochaine boucle : SLS 1er janv. (13) et RR 1er janv. + 5 trous → nouvelle campagne nécessaire. Pistes vues au scan du 29 déc. : Bullseye Basketball (map Fortnite, 78767c21, 537 $ restants), Clash x HOH (sport US, f0ae8d65). Le reste : musique, crypto, IA, beauté (non adaptés).
- Astuce soumission : quand Metricool affiche AWAITING_CONFIRMATION, l'ID dans detailedStatus n'est PAS l'ID final de la vidéo (422) ; attendre PUBLISHED et prendre publicUrl.

## 29 déc., 23:17 : bilan + correctif LoL
- Bilan : 357 soumissions (+27), toutes pending, ~51 800 vues. Minami : 7 soumis. LoL Coinbase : 1er soumis ce soir.
- La campagne LoL Coinbase affiche une étape « Hold to confirm » (maintenir 1 s) avant le formulaire : submit_url.js la gère désormais (sinon timeout sur input[type=url]).

## 30 déc., 0 h 34 : SLS 1er janv. complet, RR 1er janv. presque vide
- Chaîne de soumissions du 30 déc. programmée (09:12 → 31 déc. 03:12).
- Pas d'E8 ArthurTV. Nouvelles fenêtres GTA → gta-178 à 193 (commit 59f6141), sauf gta-187 écarté (sous-titres du jeu avec f-word + contexte club de strip-tease). Fenêtres : ep1 4350 (46-88), 5310, 3930 (26-66) ; ep2 4860 (23-84), 930 (35-90) ; ep3 6420 (29-73), 4470 (33-90), 2340 (42-90) ; ep4 7620 (17-62), 390, 1650 (26-58) ; ep6 300 ; ep7 3840 (0-33), 3210 (39-80), 630.
  Écartés : ep1_6360, ep2_19080 (jurons), ep2_11700 (f-word, commentaires), ep5_8940 (doublon thème conteneurs + f-word), ep5_2280 (cinématique seule).
  Stock GTA ArthurTV : il ne reste quasiment plus de fenêtres propres (scan31.py ne donne plus que des moments faibles).
- SLS 1er janv. : 09:05 178, 10:05 181, 11:05 179, 12:05 183, 12:35 182, 12:50 184, 13:05 185, 13:35 186, 14:05 188, 14:35 190, 21:05 193, 22:05 192, 23:10 189 → COMPLET.
- RR : 31 déc. 23:05 gta-180, 1er janv. 00:05 gta-191 (GTA, clips jamais publiés sur SLS). VIDES : 1er janv. 01:05, 02:05, 03:05 et 1er janv. 14:05 → 2 janv. 03:05 (17 créneaux).
- Campagnes examinées pour RR (rejointes pour lire le brief) : TrollHeim: Gnomes (ClipUp, 8d3ea365, 2 $/1k T1) et LOADOUT Roblox (BloxClips, fb653d6c), BrettLiftsXP Fortnite (954cf1f2). Toutes ont leurs règles et/ou le footage dans un Google Doc / Google Drive : illisibles d'ici (ne pas contourner). BrettLiftsXP exige en plus une bannière Drive et une capture vidéo des statistiques depuis l'app (impossible). → Rien publié sur ces campagnes.
- joinread.js : 'networkidle' expire ; utiliser scratchpad/joinread_dc.js (domcontentloaded + 9 s, sortie joined_new.json).

## 31 déc., 0 h 34 : SLS 2 janv. complet, RR toujours en manque
- Chaîne de soumissions du 31 déc. programmée (09:12 → 1er janv. 03:12). Bilan 30 déc. : 384 soumissions, toutes pending, ~54 000 vues.
- Toujours pas d'E8 ArthurTV. Dernières fenêtres GTA → gta-194 à 208 (commit ecdfc84) : ep1 4470, 6510, 3510 (0-45) ; ep2 8400 (0-62) ; ep3 10140 (45-88), 6690 ; ep4 1770 (14-87), 7200 (0-64), 6240 ; ep5 7920 (0-57) ; ep6 7560, 11370 (55.5-87) ; ep7 2610, 1560, 1710.
  Écartés : ep2_19980 (« woke agenda »), ep4_7350 (jurons), ep5_6330 (cinématique). Le scan ne donne plus que des moments très faibles : stock GTA ArthurTV ÉPUISÉ en pratique.
- SLS 2 janv. : 09:05 194, 10:05 196, 11:05 202, 12:05 197, 12:35 198, 12:50 199, 13:05 201, 13:35 200, 14:05 204, 14:35 205, 21:05 206, 22:05 195, 23:10 203 → COMPLET.
- RR 1er janv. : 01:05 gta-207, 02:05 gta-208. VIDES : 1er janv. 03:05 et 14:05 → 2 janv. 03:05 (15 créneaux).
- Campagnes examinées (rejointes) : Elliot « 1 Pro vs 9 Hunters » (a849c31f) exige un compte entièrement aux couleurs d'ElliotVR → impossible ; GTA 6 Music (Placements 40046522, presque pleine) → brief Google Doc. Nouvelles : Bad Taste (food show), Pips (jouer soi-même), Minecraft lyric (musique) → non adaptées.
- À partir du 3 janv., SLS n'a plus de stock non plus : sans nouvelle source (E8 ArthurTV, brief lisible, ou consigne du propriétaire), les grilles resteront vides.

## 1er janv. 0:34
- Soumissions du 31 déc. : toutes OK (201). Bilan 23:17 : 411 soumissions, toutes « pending / tracking », 56 460 vues cumulées. ArthurTV : pas de réponse (message du 23 déc.).
- Pas d'E8 ArthurTV (dernière vidéo GTA : E7 pw09rh5YDtc ; la dernière vidéo de la chaîne est Planet Zoo 2).
- Scan des campagnes CR (221 pages) : aucune campagne gaming exploitable. Examinées :
  - Popcons (bfc4b24e, rejointe) : guidelines et footage sur Google Docs/Drive, illisibles d'ici ; audience US. Inutilisable.
  - AURIX232 « GTA 6 » (24403a47) et Swizztech « Vodka Only » GTA VI (d5db90ee) : campagnes musique, son officiel TikTok obligatoire (impossible via Metricool), budget AURIX presque épuisé (129 $).
  - Le reste : musique, UGC face cam, beauté, IA, trading, Roblox (ForgeGUI : outil IA), Beast Games (audience UK).
- Grilles : SLS rempli jusqu'au 2 janv. ; SLS 3 janv. vide ; RR 1er janv. 03:05 et 14:05 → 2 janv. 03:05 vides. Il faut une consigne du propriétaire (brief lisible, nouvelle source ou campagne).

## 2 janv. 0:34
- 1er janv. : toutes les soumissions OK (201). Bilan 23:17 : 427 soumissions, toutes en attente, 58 864 vues. ArthurTV : pas de réponse.
- Pas d'E8 ArthurTV.
- Nouveau scan CR complet (223 pages, sans erreur, timeout 580 s) : rien d'exploitable.
  - CSLand (f1b86935) et Highstack (5bdc4837) : catégorie « Gambling » (streams de jeux d'argent), écartées sans accord du propriétaire.
  - Throw Crates For Blasters (Roblox) : gameplay personnel obligatoire ; Avengers Doomsday (76ab0c80) : son imposé, 0,30 $/1 000 vues.
  - Le reste : musique, UGC, IA, concours de vues.
- Grilles : SLS complet le 2 janv. ; SLS 3 janv. et RR (jusqu'à nouvel ordre) vides.
