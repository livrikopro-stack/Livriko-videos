# Suivi des vidéos LIVRIKO (passages automatiques)

## Journal des passages (le plus récent en haut, 30 lignes au maximum)
- 2026-12-01 02:37 | VIDÉO AVENT JOUR 1 (ordre de Ben) : vidéo 09 « Calendrier de l'Avent LIVRIKO : jour 1 » (24 s, lien livriko.com/avent/jour-1) | Publiée le 01/12 : Instagram, X, Facebook, YouTube Shorts, Threads 02:37 ; Pinterest 02:38 ; TikTok 02:41 ; musique : 07-jour-de-fete-universfield.mp3 | OK
- 2026-11-30 23:53 | VIDÉO QR EN : vidéo 08 « Sell your PDFs on LIVRIKO » (30 s, anglais, QR livriko.com/en/reseaux vérifié par décodage) | Publiée le 30/11 : TikTok 23:58, Instagram 23:53, X 23:52, Pinterest 23:56 (vidéo Metricool, sans lien), Facebook 23:53, YouTube Shorts et Threads 23:53 ; aucun réseau sauté ; musique : 05-synthwave-annees-80-universfield.mp3 (vraie musique de Ben, au lieu d'une musique générée par code, interdite depuis le 30/11) | OK
- 2026-11-30 00:15 | VIDÉO QR FR : Pinterest relancé (même épingle Buffer 6b0cad0129c771e720e5330f, texte inchangé, sans lien) | Pinterest publié le 30/11 à 00:13 : https://www.pinterest.com/pin/275775177179555225 ; cause : refus « this site doesn't allow pins » avec la vidéo source raw.githubusercontent.com ; solution : source vidéo remplacée par la copie Metricool (static.metricool.com) puis « publier maintenant » ; une seule épingle | OK
- 2026-11-30 00:13 | VIDÉO QR FR (2e déclenchement, doublon) : vidéo 06 déjà publiée à 00:05 par le passage précédent (commits 76ede07 à cca50a4) | Aucune nouvelle publication, pour ne pas publier deux fois et ne pas consommer les quotas ; Pinterest reste en ÉCHEC (non relancé) ; musique : aucune nouvelle (vidéo 06 inchangée) | DOUBLON IGNORÉ
- 2026-11-29 23:50 | VIDÉO QR FR : vidéo 06 « Vends tes PDF sur LIVRIKO » (30 s, QR livriko.com/reseaux vérifié par décodage) | Publiée le 30/11 à 00:05 sur TikTok, Instagram, X, Facebook, YouTube Shorts, Threads ; Pinterest en ÉCHEC (« this site doesn't allow pins », 2 essais, sans lien dans le texte) ; musique : marimba en sol majeur générée par code (make_music_06.py) | PROBLÈME Pinterest
- 2026-11-29 12:20 | Vidéo 04 « Guide du dépôt gratuit LIVRIKO » (40 s) | TikTok 29/11 12:28 ; Buffer Instagram, X, Pinterest 30/11 02:38 ; PostSyncer YouTube et Threads 29/11 13:50 ; Facebook non dû (prochaine échéance 02/12 14:40) | OK

## Règles en bref
- Rôle : uniquement les vidéos et les publications automatiques LIVRIKO. Le site livriko.com et son dépôt sont en lecture seule (couvertures, titres, prix).
- Vidéos : 1080x1920, 30 fps, H.264 + AAC, format de la vidéo 02, zone sûre x 150-930 et y 260-1440. Durée de 10 à 30 s. Première image jamais vide, musique sûre uniquement. Tout en français. Fichiers dans videos/ du dépôt Livriko-videos, où l'on ajoute sans jamais supprimer.
- Alternance : livre gratuit, puis livre payant, puis site complet (marketplace). Du 1er au 24/12, chaque vidéo est une case du calendrier de l'Avent, avec une vidéo différente par outil. Le 25/12, « Joyeux Noël » ; du 26 au 31/12, Nouvel An.
- Réseaux, rythmes et quotas (plans gratuits) :
  - TikTok « livrikopro » (Metricool) : une nouvelle vidéo à chaque passage, toutes les 37 h 12 min, 20 par mois.
  - Buffer : Instagram, X et Pinterest ensemble, toutes les 74 h 24 min, 10 par mois et 10 en attente au maximum par canal.
  - Facebook « Livriko » (Kreatoai) : toutes les 93 h.
  - PostSyncer : YouTube Shorts et Threads ensemble, toutes les 37 h 12 min, 20 par mois.
  - Jamais une publication de plus que ces quotas.
- Passages programmés (Europe/Paris, toutes les 37 h 12 min) : 29/11 12:20, 01/12 01:32, 02/12 14:44, 04/12 03:56, 05/12 17:08, 07/12 06:20, 08/12 19:32, 10/12 08:44, 11/12 21:56, 13/12 11:08, 15/12 00:20, 16/12 13:32, 18/12 02:44, 19/12 15:56, 21/12 05:08, 22/12 18:20, 24/12 07:32, 25/12 20:44, 27/12 09:56, 28/12 23:08, 30/12 12:20 (dernier : il faudra programmer janvier).
- Pinterest (30/11) : si Buffer renvoie « this site doesn't allow pins », relancer la MÊME épingle (edit_post, shareNow) avec la vidéo hébergée chez Metricool (static.metricool.com, URL renvoyée par la publication TikTok) au lieu de raw.githubusercontent.com ; jamais de lien ni de « livriko.com » dans l'épingle.
- Pinterest : gardé (décision de Ben le 30/11) ; vidéo toujours prise chez Metricool, jamais de lien livriko.com dans l'épingle ; en cas d'échec, prévenir Ben.
- Musique : uniquement les 10 vraies musiques de Ben (musiques/) ; musique fabriquée par code interdite depuis le 30/11 (scripts supprimés).
- Langue : tout s'écrit toujours en français (message final de chaque passage, notifications, journal, commits).
- Légendes : un titre propre, une légende courte avec de vrais faits, le lien livriko.com (« Lien dans la bio » sur Instagram et Pinterest), exactement 5 hashtags, et 0 à 2 emoji.
- En cas d'erreur : au début de chaque passage, je contrôle les connexions et les publications précédentes. Si un compte est déconnecté, si une publication est en erreur ou si un quota est atteint, j'envoie une notification à Ben avec le lien de reconnexion. Je le note dans state.json et je continue sur les autres réseaux. Au passage suivant, je relance la publication en erreur, ce qui ne compte pas comme une publication de plus. Si tout va bien, aucune notification n'est envoyée.
- Fichiers de référence : instructions/tache-automatique.md (consignes complètes) et state.json (état) dans le dépôt livrikopro-stack/Livriko-videos.
