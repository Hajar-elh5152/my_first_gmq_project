# GMQ710 – Projet de session

## Analyse comparative de la végétation urbaine à Sherbrooke à partir de Landsat et Sentinel-2

### Présentation

Ce projet vise à comparer différentes approches de télédétection pour identifier et caractériser les zones végétalisées de la ville de Sherbrooke.

L'objectif n'est pas uniquement de calculer les superficies végétalisées, mais aussi d'analyser l'influence du choix du satellite, de la résolution spatiale et des indices spectraux sur les résultats obtenus.

Les traitements seront développés en Python à partir de données géospatiales ouvertes.

### Problématique

Dans quelle mesure le choix du satellite, de la résolution spatiale et des indices spectraux influence-t-il l'identification et la caractérisation des zones végétalisées à Sherbrooke ?

### Objectifs

- Évaluer les caractéristiques et la qualité des images Landsat et Sentinel-2.
- Calculer et comparer les indices NDVI et NDMI.
- Étudier l'influence de la résolution spatiale sur l'identification de la végétation.
- Calculer les superficies végétalisées et des indicateurs statistiques.
- Produire des cartes et des tableaux comparatifs.
- Justifier les choix méthodologiques et présenter les limites des résultats.

### Périmètre

- **Territoire :** ville de Sherbrooke, Québec.
- **Période principale :** été 2024.
- **Données envisagées :** Landsat 8/9 Collection 2 Level-2, Sentinel-2 Level-2A et limites des arrondissements de Sherbrooke.
- **Indices étudiés :** NDVI et NDMI.
- **Analyse complémentaire possible :** comparaison de deux dates, selon les données et le temps disponible.

## Équipe

| Membre | Rôle et responsabilités |
|---|---|
| Hajar El Hatimi | Projet individuel : recherche et préparation des données, programmation Python, vérification des résultats, cartographie et documentation |

L'enseignant a confirmé qu'un projet individuel était possible. La validation du sujet approfondi reste à obtenir.

## État d'avancement

- [x] Choix initial du territoire et de la thématique.
- [x] Prise en compte des commentaires du professeur.
- [x] Révision de la définition du projet.
- [x] Identification préliminaire des sources de données.
- [x] Documentation préliminaire de leur qualité et de leurs limites.
- [ ] Validation de la nouvelle approche par l'enseignant.
- [ ] Sélection et téléchargement des scènes Landsat et Sentinel-2.
- [ ] Vérification des bandes, des métadonnées, des CRS et des valeurs NoData.
- [ ] Développement des traitements Python.
- [ ] Comparaison et validation des résultats.
- [ ] Finalisation des cartes, de la documentation et du projet.

## Méthodologie envisagée

Le programme sera organisé autour de quatre étapes principales :

1. **Préparation des données :** lecture des images, contrôle des métadonnées, gestion des nuages et des valeurs NoData, vérification des systèmes de coordonnées.
2. **Calcul des indices :** calcul du NDVI et du NDMI à partir des bandes appropriées.
3. **Analyse comparative :** comparaison des résultats selon le satellite, la résolution et les indicateurs retenus.
4. **Validation et présentation :** vérification des résultats, production de cartes et de tableaux et interprétation des différences.

La méthode définitive sera précisée après l'examen des données disponibles.

## Données et reproductibilité

- Les données originales seront conservées sans modification dans `data/raw/`.
- Les données préparées seront placées dans `data/processed/`.
- Les résultats produits seront conservés dans `data/outputs/`.
- Les jeux de données ne seront pas ajoutés au dépôt GitHub.
- Leur provenance, leur date, leur licence et leurs limites seront documentées.
- Les étapes de préparation et les paramètres seront décrits pour permettre la reproduction des résultats.
- Aucun mot de passe, jeton ou fichier confidentiel ne sera publié.

## Programmation et validation

Le projet utilisera Python avec des fonctions simples et documentées.

Les paramètres importants, notamment les chemins des fichiers et les seuils de classification, seront regroupés au début du programme ou dans une configuration claire.

Les traitements devront vérifier les valeurs NoData, la qualité des données et leur compatibilité spatiale avant les calculs.

Les résultats seront contrôlés progressivement à l'aide de statistiques, de tests simples et de vérifications cartographiques dans QGIS.

Une étape ne sera considérée comme terminée qu'après vérification de son résultat.

## Travail avec Git

- Enregistrer les modifications par commits clairs et cohérents.
- Vérifier les changements avant de les publier.
- Éviter de modifier ou de supprimer des fichiers sans nécessité.
- Conserver les décisions méthodologiques importantes dans le journal du projet.
- Utiliser la branche principale pour les versions vérifiées.

## Structure du dépôt

```text
.
├── data/
│   ├── raw/
│   ├── processed/
│   └── outputs/
├── docs/
│   ├── project-definition.md
│   ├── data-assessment.md
│   ├── solution-design.md
│   └── project-journal.md
├── src/
├── tests/
├── dashboard/
└── README.md
```

Cette structure sera adaptée uniquement si les besoins du projet le justifient.

## Suivi du projet

Le journal du projet servira à noter les étapes réalisées, les difficultés rencontrées, les décisions méthodologiques et les vérifications effectuées.

Le tableau de bord présent dans le dossier `dashboard/` pourra être actualisé pour présenter l'avancement du projet. Les exemples fictifs du modèle devront être remplacés avant son utilisation.

## Outils envisagés

- **Python :** traitements géospatiaux et calculs.
- **QGIS :** inspection des données et vérification cartographique.
- **GitHub :** suivi des modifications et documentation.

Les bibliothèques Python et les instructions d'exécution seront précisées après le choix définitif des données et de la méthode.

## Documentation du projet

- [Définition du projet](docs/project-definition.md)
- [Analyse des données](docs/data-assessment.md)
- [Conception de la solution](docs/solution-design.md)
- [Journal du projet](docs/project-journal.md)

## Références

- USGS EarthExplorer : https://earthexplorer.usgs.gov/
- Copernicus Data Space : https://dataspace.copernicus.eu/
- Données Québec : https://www.donneesquebec.ca/

Les références précises des scènes satellitaires et des jeux de données seront ajoutées après leur sélection.
