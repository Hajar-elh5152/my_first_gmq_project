# Analyse des données

## 1. Sources des données

Pour réaliser ce projet, deux jeux de données principaux sont nécessaires : les images satellites Landsat et les limites administratives des arrondissements de Sherbrooke.

| Jeu de données | Source ou lien | Format | Date des données | Conditions de licence |
|---|---|---|---|---|
| Imagerie Landsat 8/9, Collection 2 Level-2 | USGS EarthExplorer : https://earthexplorer.usgs.gov/ | GeoTIFF | Été 2024, dates des scènes à sélectionner | Données publiques, utilisation libre |
| Limites des arrondissements de Sherbrooke | Ville de Sherbrooke, Données Québec : https://donneesquebec.ca/recherche/dataset/b9dead8be4ea41f695ce5f82f0d5e93e_0 | GeoJSON | Date de validité pour 2024 à vérifier | CC BY 4.0, attribution de la source |

## 2. Description et adéquation

| Jeu de données | Contenu et variables utiles | Couverture géographique et temporelle | Pertinence pour les objectifs |
|---|---|---|---|
| Images Landsat 8/9 | Bandes rouge et proche infrarouge nécessaires au calcul du NDVI, bande QA_PIXEL pour la qualité | Images couvrant Sherbrooke durant l'été 2024, scènes exactes à confirmer | Identifier les surfaces végétalisées et estimer leur superficie |
| Limites des arrondissements | Polygones des arrondissements et attributs administratifs à vérifier | Territoire de Sherbrooke, date de validité à vérifier | Délimiter les secteurs d'analyse et comparer les proportions de végétation |

Les images Landsat permettront de calculer l'indice de végétation NDVI afin d'identifier les surfaces végétalisées. Les limites des arrondissements seront utilisées pour comparer les superficies et les pourcentages de végétation entre les différents secteurs.

Les sources ont été identifiées, mais les fichiers n'ont pas encore été téléchargés ni examinés.

## 3. Système de coordonnées et unités

- **CRS des scènes et des autres couches :** à vérifier dans les métadonnées après téléchargement.
- **Unités utilisées :** NDVI sans unité, superficies calculées en mètres carrés (m²) et en hectares (ha), après utilisation d'un système de coordonnées projeté approprié.
- **Compatibilité ou conversion nécessaire :** vérifier les systèmes de coordonnées des images Landsat et des limites des arrondissements. Une reprojection pourrait être nécessaire pour assurer leur compatibilité et calculer les superficies.

## 4. Qualité, limites et risques

- **Qualité et complétude :** vérifier la disponibilité des images Landsat pour l'été 2024, la couverture du territoire de Sherbrooke, la présence de nuages, les pixels sans données et la qualité des métadonnées. Vérifier également que les limites administratives couvrent correctement les arrondissements.

- **Limites ou biais connus :** la résolution spatiale de 30 m des bandes Landsat utilisées peut limiter la détection des petites surfaces végétalisées. Le choix du seuil NDVI peut également influencer les résultats. La date de validité des limites administratives reste à vérifier.

- **Effet possible sur les résultats :** certaines petites zones de végétation pourraient ne pas être détectées correctement. La présence de nuages et les différences entre les dates d'acquisition peuvent également influencer les superficies estimées. Des vérifications seront nécessaires avant de comparer les arrondissements.
