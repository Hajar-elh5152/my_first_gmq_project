# Analyse des données

## 1. Sources des données

Le projet nécessite trois principaux jeux de données : des images Landsat, des images Sentinel-2 et les limites administratives des arrondissements de Sherbrooke.

| Jeu de données | Source ou lien | Format | Date des données | Conditions de licence |
|---|---|---|---|---|
| Landsat 8/9 Collection 2 Level-2 | USGS EarthExplorer : https://earthexplorer.usgs.gov/ | GeoTIFF | Été 2024, scènes exactes à sélectionner | Domaine public, mention de l'USGS recommandée |
| Sentinel-2 Level-2A | Copernicus Data Space : https://browser.dataspace.copernicus.eu/ | SAFE / JPEG2000 | Été 2024, scènes exactes à sélectionner | Accès libre selon les conditions du programme Copernicus |
| Limites des arrondissements de Sherbrooke | Ville de Sherbrooke, Données Québec : https://donneesquebec.ca/recherche/dataset/b9dead8be4ea41f695ce5f82f0d5e93e_0 | GeoJSON | Version disponible ; validité pour 2024 à vérifier | Licence de la fiche de données à confirmer |

## 2. Description et adéquation

| Jeu de données | Contenu et variables utiles | Couverture géographique et temporelle | Pertinence pour les objectifs |
|---|---|---|---|
| Landsat 8/9 | Bandes rouge (SR_B4), proche infrarouge (SR_B5), infrarouge à ondes courtes (SR_B6) et QA_PIXEL ; résolution de 30 m | Sherbrooke, été 2024 ; dates et couverture nuageuse à vérifier | Calcul des indices NDVI et NDMI et cartographie de la végétation à 30 m |
| Sentinel-2 | Bandes rouge (B04), proche infrarouge (B08), infrarouge à ondes courtes (B11) et classification SCL ; résolutions de 10 et 20 m | Sherbrooke, été 2024 ; dates et couverture nuageuse à vérifier | Calcul des indices NDVI et NDMI et étude de l'influence d'une résolution spatiale plus fine |
| Limites des arrondissements | Polygones et attributs administratifs | Ville de Sherbrooke ; date de validité à vérifier | Délimitation du territoire et calcul de statistiques par arrondissement |

Landsat et Sentinel-2 seront comparés afin d'évaluer les différences liées à la résolution spatiale et aux caractéristiques des images.

Le NDVI sera utilisé pour identifier et caractériser la couverture végétale. Le NDMI fournira une information complémentaire sur l'humidité relative de la végétation.

Les indicateurs envisagés sont les superficies végétalisées, leur pourcentage par arrondissement et les valeurs moyennes des indices spectraux.

Les sources ont été identifiées, mais les scènes exactes et leur qualité restent à vérifier après téléchargement.

## 3. Système de coordonnées et unités

- **CRS des scènes et des autres couches :** à vérifier dans les métadonnées après téléchargement des fichiers.
- **Unités utilisées :** NDVI et NDMI sans unité ; superficies calculées en mètres carrés (m²) et en hectares (ha) ; pourcentages exprimés en %.
- **Compatibilité ou conversion nécessaire :** vérifier les systèmes de coordonnées et choisir un système projeté approprié aux calculs de superficie.
- **Résolutions spatiales :** Landsat à 30 m ; Sentinel-2 à 10 m pour les bandes utilisées pour le NDVI et à 20 m pour la bande SWIR du NDMI. Un rééchantillonnage et une harmonisation spatiale seront nécessaires pour certaines comparaisons.

## 4. Qualité, limites et risques

- **Qualité et complétude :** vérifier les dates d'acquisition, la couverture de Sherbrooke, la présence de nuages et d'ombres, les valeurs NoData, les métadonnées ainsi que la disponibilité des bandes nécessaires. Vérifier également la validité des limites administratives.

- **Limites ou biais connus :** les différences de résolution spatiale et de réponse spectrale entre Landsat et Sentinel-2 peuvent influencer les valeurs des indices et les superficies détectées. Les petites surfaces végétalisées risquent d'être moins bien représentées dans les images Landsat. Les différences de dates et le choix des seuils NDVI peuvent également modifier les résultats.

- **Effet possible sur les résultats :** les superficies végétalisées estimées peuvent varier selon le satellite et la méthode utilisée. Il sera nécessaire de masquer les pixels invalides, d'appliquer correctement les facteurs de conversion des réflectances et de comparer les résultats sur une base spatiale commune. Les résultats seront vérifiés à l'aide de cartes et de statistiques dans Python et QGIS.

L'évaluation détaillée de la qualité sera complétée après la sélection et l'inspection des images.
