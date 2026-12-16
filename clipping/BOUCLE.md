# Boucle de clipping (demande du propriétaire, 16 déc. : « passer les journées à clipper »)

Objectif : 2 clips par heure sur TikTok @sous.la.surface35, de 9 h à 23 h (Europe/Paris), à :00 et :30.
Volume à augmenter quand les premiers clips sont validés et si les vues ne s'effondrent pas.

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
3. **Contrôle qualité** : regarder une planche d'images de chaque clip avant de programmer.
4. **Reprogrammer le réveil suivant** (send_later, +30 min) si aucun n'existe déjà. Sans ça, la boucle s'arrête.
5. Tenir à jour la liste des sources utilisées dans NOTES.md.

## Garde-fous (règles des campagnes)
- Jamais le même clip deux fois, jamais de repost brut : chaque clip = un moment différent.
- NBA : pas de bagarre ni blessure en sujet, pas de paris, pas de musique ajoutée, scores exacts.
- GTA : un vrai début-milieu-fin, pas de voix IA.
- Si Content Rewards bloque les soumissions (trop de clips en attente), ou si les vues tombent à 0 plusieurs fois de suite : ralentir et prévenir le propriétaire.
