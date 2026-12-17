# Vidéos courtes (reels Instagram et TikTok)

Générateur des vidéos verticales 1080 × 1920 de Trails of Impact. Chaque vidéo est une page HTML animée par une fonction `render(t)` ; on la filme image par image avec Playwright, puis on l'encode avec ffmpeg.

- `common.py` : couleurs, typographies (Barlow Condensed, Barlow, Fraunces, depuis `site/assets/fonts`), lignes de relief, grain, dossards, outils d'animation.
- `endcard.py` : carton de fin (logo, « Un chemin à la fois. », trailsofimpact.org).
- `v1.py` « Nos statuts sont prêts », `v2.py` « 106 enfants », `v3.py` « Il me manque 2 personnes » : une vidéo par fichier.
- `assets/` : logo détouré, grain, lignes de relief, photos recadrées sans visage d'enfant, portrait de Victoria.

Fabriquer une vidéo :

```
python3 v1.py                                   # écrit build/v1.html
node render.js build/v1.html build/v1 13.5 30  # images
ffmpeg -framerate 30 -i build/v1/f%04d.jpg -f lavfi -i anullsrc=channel_layout=stereo:sample_rate=48000 -shortest \
  -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -movflags +faststart -c:a aac -b:a 128k v1.mp4
```

Vérifier quelques images avant l'encodage : `node render.js build/v1.html build/chk 13.5 30 0,2,5,9`.

Les vidéos publiées sont copiées dans la branche `main`, dossier `reseaux/AAAA-MM/`, puis programmées dans Metricool.

Règles : aucun visage d'enfant identifiable sans accord écrit des parents ; l'accroche doit être lisible dès la première image ; zones sûres : texte important entre 150 et 1550 px de haut, à moins de 960 px du bord gauche dans la moitié basse.
