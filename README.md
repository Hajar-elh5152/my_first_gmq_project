# Analyse comparative de la végétation urbaine à Sherbrooke à partir de Landsat et Sentinel-2

**Cours :** GMQ710 - Analyse et programmation en géomatique  
**Université :** Université de Sherbrooke  
**Étudiante :** Hajar El Hatimi  
**Session :** Automne 2026

## 1. Présentation du projet

Ce projet vise à comparer deux sources d'images satellitaires, Landsat 9 et Sentinel-2, pour cartographier et caractériser la végétation urbaine à Sherbrooke.

L'analyse porte sur les quatre arrondissements de la ville. Elle repose sur le calcul de deux indices spectraux :

- **NDVI** (*Normalized Difference Vegetation Index*) : indice utilisé pour caractériser la présence et la vigueur de la végétation.
- **NDMI** (*Normalized Difference Moisture Index*) : indice sensible à la teneur en eau de la végétation.

L'objectif est d'examiner les ressemblances et les différences entre les résultats des deux satellites, notamment en fonction de leur résolution spatiale.

## 2. Données utilisées

| Données | Date | Résolution | Utilisation |
|---|---|---|---|
| Sentinel-2 Level-2A | 29 août 2024 | 10 m et 20 m | Calcul des indices |
| Landsat 9 Collection 2 Level-2 | 4 septembre 2024 | 30 m | Calcul des indices |
| Limites administratives de Sherbrooke | Données municipales | Vectorielle | Délimitation de la zone d'étude |

Les données Sentinel-2 proviennent du programme Copernicus. Les données Landsat proviennent de l'USGS et ont été obtenues à partir du catalogue Microsoft Planetary Computer.

Les images satellitaires ne sont pas incluses dans ce dépôt en raison de leur volume.

## 3. Méthodologie

Le traitement a été réalisé en Python, principalement avec Rasterio, GeoPandas, NumPy et Matplotlib.

### 3.1. Vérification des données

Les données ont été examinées avant les analyses afin de vérifier :

- Les systèmes de coordonnées.
- Les résolutions spatiales.
- L'alignement des bandes.
- La couverture géographique de Sherbrooke.
- Les valeurs NoData.
- La présence de nuages et d'ombres.

Une première image Landsat 8 du 27 août 2024 a été examinée, mais seulement **39,15 % des pixels** de Sherbrooke passaient le contrôle de qualité.

Une image Landsat 9 du 4 septembre 2024 a ensuite été retenue, avec **99,55 % de pixels exploitables** selon le masque de qualité utilisé.

### 3.2. Préparation des images

Les bandes Sentinel-2 et Landsat ont été découpées selon les limites administratives de Sherbrooke.

Les images Sentinel-2 ont été traitées en EPSG:32618 et les images Landsat en EPSG:32619.

Les données de réflectance ont été converties à partir des coefficients propres à chaque produit satellitaire.

### 3.3. Calcul des indices

Les indices utilisés sont :

**NDVI = (NIR − Rouge) / (NIR + Rouge)**

**NDMI = (NIR − SWIR) / (NIR + SWIR)**

Pour Sentinel-2 :
- NDVI : bandes B08 et B04, à 10 m.
- NDMI : bandes B8A et B11, à 20 m.

Pour Landsat 9 :
- NDVI : bandes B05 et B04, à 30 m.
- NDMI : bandes B05 et B06, à 30 m.

Les nuages, les ombres et certains pixels invalides ont été exclus à l'aide des masques SCL (Sentinel-2) et QA_PIXEL (Landsat).

### 3.4. Comparaison des résultats

Pour comparer les deux satellites, les indices Sentinel-2 ont été reprojetés et agrégés sur la grille Landsat à 30 m.

Les différences ont été calculées uniquement pour les pixels disposant d'une valeur valide dans les deux images.

La différence est définie par :

**Différence = Indice Sentinel-2 − Indice Landsat**

Deux indicateurs ont été calculés :

- La différence moyenne.
- L'écart absolu moyen.

## 4. Résultats

### 4.1. Comparaison du NDVI

| Indicateur | Résultat |
|---|---:|
| Pixels valides communs | 380 832 |
| Moyenne Sentinel-2 | 0,7396 |
| Moyenne Landsat 9 | 0,7365 |
| Différence moyenne | +0,0031 |
| Écart absolu moyen | 0,0567 |

Les moyennes NDVI sont proches, mais les différences spatiales indiquent que les deux satellites ne produisent pas des valeurs identiques à tous les endroits.

![Comparaison NDVI](figures/comparison_ndvi.png)

![Différences NDVI](figures/difference_ndvi.png)

### 4.2. Comparaison du NDMI

| Indicateur | Résultat |
|---|---:|
| Pixels valides communs | 380 840 |
| Moyenne Sentinel-2 | 0,3044 |
| Moyenne Landsat 9 | 0,3222 |
| Différence moyenne | −0,0178 |
| Écart absolu moyen | 0,0341 |

Le NDMI présente une différence moyenne négative, ce qui indique des valeurs Sentinel-2 légèrement inférieures à Landsat 9 sur les pixels comparés.

![Comparaison NDMI](figures/comparison_ndmi.png)

![Différences NDMI](figures/difference_ndmi.png)

## 5. Limites de l'approche

Cette analyse présente plusieurs limites :

1. **Différence temporelle :** les images ont été acquises à six jours d'intervalle. Les conditions de végétation et d'humidité ont pu évoluer.

2. **Résolution spatiale :** Sentinel-2 fournit des images à 10 m et 20 m, contre 30 m pour Landsat. L'agrégation à 30 m peut atténuer certaines variations locales.

3. **Différences spectrales :** les bandes proche infrarouge des deux satellites ne sont pas strictement identiques, particulièrement pour le NDMI.

4. **Masques de qualité :** les classifications SCL et QA_PIXEL reposent sur des méthodes différentes. Leurs zones valides ne sont pas nécessairement équivalentes.

5. **Agrégation spatiale :** certains pixels Sentinel-2 agrégés peuvent reposer sur une couverture partielle en données valides.

6. **Validation :** les résultats ont fait l'objet de contrôles techniques et d'une inspection visuelle dans QGIS. Aucune validation indépendante sur le terrain n'a été réalisée.

Les différences observées ne peuvent donc pas être attribuées uniquement aux caractéristiques de la végétation.

## 6. Organisation du projet

```text
GMQ710-Projet-Final/
├── data/
│   ├── raw/
│   └── processed/
├── figures/
├── src/
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

- `src/` : programmes de traitement et de validation.
- `data/raw/` : données sources conservées localement.
- `data/processed/` : données intermédiaires et résultats raster.
- `figures/` : cartes produites avec Python.
- `main.py` : point d'entrée de la chaîne de traitement.
- `requirements.txt` : bibliothèques Python nécessaires.

Les dossiers de données ne sont pas transmis dans le dépôt GitHub.

## 7. Exécution du programme

Le projet utilise Python 3.10.

Installer les dépendances :

```bash
python -m pip install -r requirements.txt
```

L'exécution nécessite les images satellitaires et les limites administratives dans les dossiers attendus par les scripts.

Après préparation des données, la chaîne de traitement peut être lancée avec :

```bash
python main.py
```

**Remarque :** le point d'entrée principal et la reproductibilité complète de la chaîne doivent encore être vérifiés. Certains scripts dépendent des noms et des emplacements des fichiers locaux.

## 8. Perspectives

Plusieurs améliorations seraient possibles :

- Étudier plusieurs dates pour mieux caractériser les variations temporelles.
- Ajouter d'autres indices de végétation.
- Comparer les résultats selon les types d'occupation du sol.
- Effectuer une validation avec des observations indépendantes.
- Approfondir l'analyse des écarts entre les résolutions spatiales.

## 9. Conclusion

Ce projet a permis de mettre en place une chaîne de traitement Python pour calculer et comparer les indices NDVI et NDMI issus de Sentinel-2 et Landsat 9 sur le territoire de Sherbrooke.

Les résultats montrent des moyennes relativement proches entre les deux satellites, mais également des différences spatiales.

L'analyse souligne l'importance du contrôle de qualité des données, de l'harmonisation spatiale et de la prise en compte des limites méthodologiques dans les comparaisons satellitaires.