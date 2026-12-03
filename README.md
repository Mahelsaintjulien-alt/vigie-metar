# Vigie METAR

Application web (une seule page, sans serveur) pour suivre en direct, depuis le téléphone, les relevés des
5 stations de résolution Polymarket : **KLGA** (New York), **KLAX** (Los Angeles), **KMIA** (Miami),
**WSSS** (Singapour), **WMKK** (Kuala Lumpur).

Le téléphone interroge lui-même les sources (toutes acceptent les appels depuis un navigateur) : rien ne tourne
sur le Mac, l'app marche en déplacement même Mac éteint.

## Contenu

```
docs/                   ← le site publié par GitHub Pages (branche main, dossier /docs)
  index.html            ← toute l'app (HTML + CSS + JS)
  manifest.webmanifest  ← pour « Sur l'écran d'accueil »
  icon-*.png            ← icônes (régénérables : python3 make_icons.py)
make_icons.py
```

## Règle appliquée (texte des marchés Polymarket, vérifié le 2026-12-03)

- Source de résolution : METAR publiés par l'Aviation Weather Center (`aviationweather.gov/api/data/metar`).
- Valeur qualifiante : max (ou min) des **METAR de routine** de la journée **locale** ; les **SPECI ne comptent pas** ;
  tout rapport qui n'est pas un SPECI compte, y compris hors de l'heure nominale.
- Température : groupe `T` des remarques au dixième de °C ; à défaut, groupe du corps en degrés entiers.
- °F = °C × 9/5 + 32, arrondi à l'entier, ,5 exact vers le haut. °C : même arrondi.

Contrôle fait le 2026-12-03 : max et min calculés par l'app = calcul direct sur l'AWC pour les 5 stations
(2 journées), et les tranches gagnantes officielles du 2 déc. contiennent le max calculé.

## Sources de données

| Donnée | Source | Remarque |
|---|---|---|
| METAR de routine | IEM `asos.py` (`report_type=3`) | **1 requête par cycle** : IEM bloque (HTTP 429) dès 2 requêtes rapprochées. Attente croissante en cas de refus. |
| Historique du jour, SPECI, lectures 5 min | IEM `api/1/obhistory.json` | Sert aussi de secours si `asos.py` refuse. |
| Prévision | Open-Meteo (1 requête pour les 5 stations) | Recalée sur l'écart au dernier METAR, indicative. |
| Marché | Polymarket Gamma `events/slug/...` | Prix = milieu de fourchette si écart ≤ 10 ¢, sinon dernier échange. |

Pièges connus :
- **WSSS et WMKK émettent un METAR toutes les 30 min.** IEM ne range que ceux de :00 en « routine » ; ceux de
  :30 sont des METAR officiels (l'AWC les publie comme tels) et comptent pour Polymarket. L'app les reprend
  via l'historique et la grille horaire de la station (`rmin` dans `STATIONS`).
- **Les lectures 5 min ASOS (stations US) sont au degré Celsius entier** (`T01600110` = 16,0 °C) : l'app les
  affiche en fourchette (16 °C → 60 à 62 °F) et ne les trace qu'après le dernier METAR.

## En ligne

**https://mahelsaintjulien-alt.github.io/vigie-metar/** (GitHub Pages : branche `main`, dossier `/docs`).
Sur iPhone : ouvrir l'adresse dans Safari → Partager → « Sur l'écran d'accueil ».

Publier une modification : commit puis push depuis ce dossier, le site est à jour 1 à 2 min plus tard.

```bash
cd ~/polymarket_weather_live && git add -A && git commit -m "…" && git push
```

Test local (Mac et téléphone sur le même Wi-Fi) :

```bash
python3 -m http.server 8770 --bind 0.0.0.0 --directory ~/polymarket_weather_live/docs
```

puis ouvrir `http://<adresse-du-mac>:8770` sur le téléphone.

## Ajouter ou retirer une station

Éditer le tableau `STATIONS` en haut du script de `docs/index.html` : code OACI, code IEM et réseau IEM
(`XX_ASOS`), fuseau, unité du marché, coordonnées, `slug` Polymarket, `hf` (lectures 5 min, US seulement),
`rmin` (minutes d'émission des METAR de routine).
