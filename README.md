# Data Intelligence : Optimisation de l'implantation d'un Coffee-Shop a Paris

## Le Probleme

Le prix du metre carre a Paris est l'un des plus eleves d'Europe. Se tromper d'emplacement pour un commerce de bouche, c'est risquer plusieurs annees d'exploitation deficitaire avant meme d'avoir servi le premier cafe. Dans ce contexte, l'intuition seule ne suffit pas.

La question est la suivante : comment la data peut-elle securiser une decision d'investissement immobilier commercial dans une ville aussi dense et aussi couteuse que Paris ?

Ce projet repond a cette question en appliquant une logique d'analyse de flux a la recherche d'un emplacement optimal pour un coffee-shop oriente etudiants et travailleurs nomades.

---

## Approche Methodologique

L'hypothese centrale est que la clientele cible — etudiants, doctorants, freelances — gravite autour de deux types d'equipements publics : les bibliotheques municipales (qui generent un besoin de lieux de travail alternatifs) et les campus universitaires (qui concentrent le flux). Un arrondissement presentant une forte densite de ces deux types de points, sans offre de qualite existante, constitue une "zone blanche" a fort potentiel commercial.

### Etapes de l'analyse

1. Constitution d'un jeu de donnees georeferencees des 68 bibliotheques municipales parisiennes et des principaux campus d'Ile-de-France.
2. Calcul de la distance entre chaque arrondissement et les points de flux, via la formule de Haversine.
3. Calcul d'un score composite par arrondissement (flux etudiant pondere par la distance + densite de bibliotheques dans un rayon de 1 km).
4. Identification des zones blanches : arrondissements a score eleve mais faible concurrence identifiee.
5. Restitution visuelle via une carte interactive Folium.

---
---
![Aperçu du Dashboard](assets/dashboard.png)
<p align="center"><img src="assets/dashboard.png" width="800"></p>
---
![Aperçu du Dashboard](assets/dashboard2.png)
<p align="center"><img src="assets/dashboard2.png" width="800"></p>
---
![Aperçu du Dashboard](assets/dashboard3.png)
<p align="center"><img src="assets/dashboard3.png" width="800"></p>
---
![Aperçu du Dashboard](assets/dashboard4.png)
<p align="center"><img src="assets/dashboard4.png" width="800"></p>
---
![Aperçu du Dashboard](assets/dashboard5.png)
<p align="center"><img src="assets/dashboard5.png" width="800"></p>
---
## Technique

### Stack utilisee

- **Python 3.10+**
- **Folium** : generation de la carte interactive (heatmap, cercles, marqueurs, controle des couches)
- **GeoPandas** : manipulation des donnees geographiques et decoupage par arrondissement
- **Math / Haversine** : calcul de distances GPS sans dependance externe
- **Open Data Paris** : source de reference pour les bibliotheques municipales (`data.gouv.fr`, `opendata.paris.fr`)

### Fonctions cles

#### `haversine(lat1, lon1, lat2, lon2)`
Calcule la distance reelle en kilometres entre deux coordonnees GPS en tenant compte de la courbure terrestre. Formule standard utilisee en geolocalisation.

#### `compter_points_dans_rayon(lat, lon, points, rayon_km)`
Retourne le nombre d'equipements (bibliotheques ou campus) situes dans un rayon donne autour d'un centre. Utilise pour quantifier la densite locale.

#### `calculer_flux_etudiant_pondere(lat, lon, rayon_km)`
Agrege le nombre d'etudiants des campus situes dans le rayon, en appliquant un coefficient d'attenuation inverse a la distance. Un campus a 200 metres pese davantage qu'un campus a 1,2 km.

#### `score_zone(arrondissement_id)`
Fonction de scoring composite : 40 % base sur la densite de bibliotheques, 60 % base sur le flux etudiant pondere. Retourne un score sur 100.

#### `generer_carte(resultats, fichier_sortie)`
Produit la carte interactive au format HTML. Superpose : heatmap du flux etudiant, marqueurs des bibliotheques (bleu), marqueurs des campus (rouge), cercles colores par score (vert = faible, rouge = fort). Inclut un controle des couches et une legende.

---

## Resultats

La carte generee (`index.html`) permet de visualiser en un coup d'oeil les zones les plus pertinentes. Les arrondissements du 5e, 6e et 13e ressortent systematiquement en tete du classement, combines a une forte concentration d'equipements et a un flux etudiant massif (Sorbonne, Paris 6, Paris 7, INALCO, ENS).

Les arrondissements peripheriques (15e, 19e, 20e) presentent quant a eux des profils interessants pour une strategie de deuxieme emplacement : flux etudiant en croissance, concurrence moindre, loyers inferieurs.

---

## Utilisation

### Prerequis

```bash
pip install folium geopandas
```

### Execution

```bash
python Paris_Retail_Opti.py
```

Le script affiche dans le terminal le classement des 20 arrondissements et genere le fichier `index.html` dans le repertoire courant.

### Visualisation

Ouvrir `index.html` dans un navigateur. Aucun serveur web n'est necessaire.

---

## Structure du projet

```
.
├── Paris_Retail_Opti.py   # Script principal d'analyse et de generation de carte
├── index.html             # Carte interactive generee (sortie)
└── README.md              # Documentation du projet
```

---

## Sources de donnees

- Bibliotheques municipales de Paris : [opendata.paris.fr](https://opendata.paris.fr)
- Effectifs etudiants : Ministere de l'Enseignement Superieur, enquete SISE
- Decoupage administratif des arrondissements : [data.gouv.fr](https://www.data.gouv.fr)

---

## Contexte

Ce projet est une adaptation du module "Chicago Retail Location Optimization" de la formation Microsoft Data Science. Il transpose la methodologie d'analyse de flux commerciaux au marche parisien, en substituant les criteres de scoring au contexte local (prix du foncier, densite etudiante, equipements publics).
