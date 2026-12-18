# Boucle de clipping (demande du propriétaire, 16 déc. : « passer les journées à clipper »)

## NOUVELLE RÉPARTITION (décision du propriétaire, 16 déc. 20 h 40) : PRIORITAIRE sur la suite
Replay Rush fait 0 vue (compte neuf), Sous la Surface marche (GTA 01 : 12 000 vues). Donc :
- **Sous la Surface TikTok = moitié GTA, moitié NBA** sur sa grille de 13 créneaux :
  GTA à 09:05, 11:05, 12:35, 13:05, 14:05, 21:05, 23:10 (7) ; NBA à 10:05, 12:05, 12:50, 13:35, 14:35, 22:05 (6).
  Clips GTA : TikTok seul, légende anglaise avec @arthurtvlive, `commercialContentThirdParty: true`.
  Clips NBA retirés de TikTok : gardés en YouTube Short seul (provider youtube) au même horaire, réutilisables plus tard sur TikTok Sous la Surface.
- **Replay Rush = 2 clips GTA par jour seulement** (réchauffement du compte), le 17 déc. : 17:00 (hydravion) et 20:05 (voiture-fusée).
  La grille Replay Rush de 14 clips par jour ci-dessous est suspendue.
- Clips GTA de Replay Rush en réserve (brouillons, jamais publiés, utilisables sur Sous la Surface) : route/panneaux, mort et argent perdu, méduses, voleur poli.
- Brouillons Replay Rush marqués « DOUBLON » = déjà déplacés sur Sous la Surface : ne jamais publier.
- **Replay Rush 18 déc.** : 14:05 (hélico + alligator) et 19:05 (trois étoiles) seulement. Tout réveil qui demande de remplir Replay Rush à 14 clips par jour est obsolète : ne pas le faire.
- Réserve GTA (brouillons Replay Rush non marqués DOUBLON, médias dans clips/ sur GitHub) pour les créneaux GTA de Sous la Surface : panneaux, argent perdu, méduses, voleur poli, tonneau en avion, saut raté, jet-ski, évasion 1 percent, camionnette de plombier, si près du but, PNJ aimbot.
- Total TikTok Sous la Surface inchangé : 13 clips + vidéo de 18 h = 14 sur 24 h glissantes.

## COMPTES (depuis le 16 déc.)
- **Sous la Surface** (TikTok @sous.la.surface35, marque Metricool 7503487) : français, NBA France + vidéo quotidienne Sous la Surface.
- **Replay Rush** (TikTok @replay.rush11, marque Metricool **8968881**) : 100 % anglais, GTA (ArthurTV), jeux vidéo et campagnes anglophones.
  **Au maximum dès le départ (décision du propriétaire, 16 déc.)** : 14 clips par jour.
  Grille Replay Rush à partir du 18 déc. (heures américaines, validé par le propriétaire) : 14:05, 15:05, 16:05, 17:05, 18:05, 19:05, 20:05, 21:05, 22:05, 23:05, 00:05, 01:05, 02:05, 03:05 (heure de Paris).
  Le 17 déc. reste sur l'ancienne grille (9:05 et 17:00 déjà programmés + créneaux libres). Ne jamais poster le même clip sur les deux comptes (interdit par les campagnes).
- Les deux comptes sont reliés à Content Rewards : autosubmit.js trouve le post quel que soit le compte.
- Chaque compte a sa propre limite TikTok de 15 posts / 24 h.
- **YouTube** (chaîne @solaireicare4109, reliée à Content Rewards le 16 déc. ; à relier à la marque Metricool 7503487) : chaque clip NBA est aussi publié en Short
  (provider youtube, `"youtubeData": {"title": "<titre> #Shorts", "type": "short", "privacy": "public", "madeForKids": false, "category": "SPORTS"}`).
  NBA et Spyro paient YouTube ; GTA (ArthurTV) ne paie que TikTok. submit_all.js gère les liens YouTube (youtube.com/shorts/ID).

## LIMITE TIKTOK (découverte le 16 déc. à 15 h)
TikTok refuse les publications via l'API au-delà de **15 posts par 24 heures glissantes** sur le compte, vidéo Sous la Surface comprise
(erreur Metricool : « too many posts via OpenAPI in the last 24 hours »). Un post refusé ne part pas du tout.
=> **13 clips par jour au maximum** + la vidéo Sous la Surface (18 h), sur une grille FIXE identique chaque jour,
pour que chaque créneau se libère 24 h plus tard au même moment.

Grille quotidienne des clips (Europe/Paris) : 09:05, 10:05, 11:05, 12:05, 12:35, 12:50, 13:05, 13:35, 14:05, 14:35, 21:05, 22:05, 23:10.
Rien entre 14:40 et 21:00 (la vidéo Sous la Surface part à 18 h ; le 16 déc. exceptionnellement à 18 h 10).
Ne jamais ajouter un post hors grille sans recompter les publications des 24 h précédentes (getScheduledPosts + les publiés).
Pour plus de volume : il faut un deuxième compte TikTok (chaque compte a sa propre limite).

Clips en réserve (brouillons Metricool, draft=true) : les clips non publiés du 16 déc. Les reprogrammer sur les créneaux libres
de la grille (draft=false + nouvelle date) avant d'en fabriquer de nouveaux. Le clip Harper « La finale démarre fort » (erreur du 16 à 15 h) est aussi à reprendre.

## À chaque réveil (toutes les 30 min, à :04 et :34)
1. **Soumettre** tout post publié depuis moins de 30 min :
   `cd /root/.cr && NODE_PATH=$(npm root -g) node autosubmit.js <campagne> "<début de légende>"`
   NBA 214bf1e1-be34-4cb0-be20-2fff2e2c9c35 · GTA 6e9ca548-f36c-42c2-abc0-61f89b4b53ba · Spyro c984f91a-b831-4be3-a2f6-fb50def82e1c
   Ne pas finir le réveil sans `OK`. Sinon : PushNotification immédiate avec le lien.
2. **Garder 3 heures d'avance** dans Metricool (getScheduledPosts). S'il manque des créneaux :
   - NBA : prendre le résumé suivant non utilisé dans /root/clips/nba/index.tsv (déjà faits : 13, 1),
     transcrire (clip.py), repérer les actions (ruptures de plan + commentaire), 6 à 8 clips de 12 à 30 s,
     `layout: full` + `cta`, noms de joueurs corrigés à la main, légende avec @primevideosportfr et #NBA #PrimeVideo #PrimeVideoSport #ad.
   - GTA : moments suivants de la playlist (sous-titres auto, ep*.segs.json), 25 à 45 s, sous-titres, mention @arthurtvlive.
   - Alterner les campagnes, jamais deux clips du même match d'affilée si possible.
   - Pousser les mp4 dans clips/ (git pull --rebase avant, la tâche Sous la Surface pousse aussi), puis programmer avec le lien raw **par identifiant de commit** (`raw.githubusercontent.com/icaresolaire-alt/souslasurface/<sha>/clips/...`) : le lien `main` renvoie 404 quelques minutes après un push. Vérifier 200.
   - Transcription : modèle `small` (~9 min par résumé de 10 min), en avant-plan : les tâches de fond sont coupées à la fin de chaque réponse.
3. **Accroche** (validé le 16 déc.) : le clip démarre sur le moment fort, ou montre 1 s du moment fort avant de remonter ; titre à l'écran précis (nom, chiffre, lieu).
4. **Contrôle qualité** : regarder une planche d'images de chaque clip avant de programmer.
4. **Reprogrammer le réveil suivant** (send_later, +30 min) si aucun n'existe déjà. Sans ça, la boucle s'arrête.
5. Tenir à jour la liste des sources utilisées dans NOTES.md.

## Soumission générique (à préférer)
`cd /root/.cr && NODE_PATH=$(npm root -g) node submit_all.js 20` : soumet chaque post « eligible » des deux comptes sur la bonne campagne
(repérée par la mention : @primevideosportfr = NBA, @arthurtvlive = GTA, @spyro = Spyro), en réessayant chaque minute pendant 20 min.
Encodage GTA : `crf: 23, maxrate: '9M'` dans le plan (fichiers 10 à 25 Mo).
Gros mots dans les sous-titres masqués (f**, s**).

## Réglage TikTok des clips de campagne (décision du propriétaire, 16 déc.)
Tous les NOUVEAUX clips de campagne : `"tiktokData": {"title": ..., "privacyOption": "PUBLIC_TO_EVERYONE", "commercialContentThirdParty": true}`
(déclaration « contenu de marque tierce »). Ne pas modifier les posts déjà programmés avant cette décision.

## YouTube (GTA) : quota
Si yt-dlp renvoie 429 / « Failed to extract any player response » : stand-by, un seul nouvel essai à chaque réveil horaire (décision du propriétaire). Ne jamais enchaîner les essais.

## Hashtags (tendances Virlo du 14-15 déc. 2026, à revoir chaque semaine)
- NBA (Sous la Surface) : obligatoires `#NBA #PrimeVideo #PrimeVideoSport #ad` + `#basketball #nbacup` (matchs de NBA Cup).
- GTA (Replay Rush) : `#GTA6 #gta6gameplay #gta6clips #gaming #gamingontiktok` (+ `#funnygamingmoment` si le clip est drôle).
- Spyro : `#Ad` seul sur sa ligne puis 3 hashtags au maximum (règle du brief).
Uniquement des tags liés au contenu : les tags hors sujet sont du « bait posting » interdit par les campagnes.

## Garde-fous (règles des campagnes)
- Jamais le même clip deux fois, jamais de repost brut : chaque clip = un moment différent.
- NBA : pas de bagarre ni blessure en sujet, pas de paris, pas de musique ajoutée, scores exacts.
- GTA : un vrai début-milieu-fin, pas de voix IA.
- Si Content Rewards bloque les soumissions (trop de clips en attente), ou si les vues tombent à 0 plusieurs fois de suite : ralentir et prévenir le propriétaire.

## YouTube Shorts : soumission par lien (16 déc.)
Le compte YouTube relié sur Content Rewards (solaireicare4109) est souvent « unavailable, reason: quota » : les Shorts n'apparaissent alors pas dans candidate-videos et `submit_all.js` ne les voit pas.
Après chaque Short publié : prendre `publicUrl` dans getScheduledPosts (Sous la Surface, réseau youtube) puis
`cd /root/.cr && NODE_PATH=$(npm root -g) node submit_url.js <campagne> https://www.youtube.com/shorts/<id>` (vérifier `OK ... 201`). Testé : 201 pour 5cVDrTD4ub0.

## Ordre des soumissions (18 déc.)
Soumettre d'abord les Shorts YouTube publiés (submit_url.js, via getScheduledPosts), PUIS lancer submit_all.js avec réessais. Sinon les réessais TikTok (jusqu'à 6 min) font dépasser les 30 min pour le Short (Short de 12:50 perdu le 18 déc.).
