# Définition du projet

Remplacez les indications entre crochets par les informations propres à votre projet.

## 1. Titre du projet

*But : résumer le sujet et, si possible, le territoire étudié.*

Analyse comparative des méthodes de cartographie et de caractérisation de la végétation urbaine à Sherbrooke à partir des images Landsat et Sentinel-2.

## 2. Contexte et besoin

*But : expliquer pourquoi le sujet est important et à qui le projet pourrait être utile.*

Analyse et comparaison de la couverture végétale entre les arrondissements de Sherbrooke à partir d'images Landsat.

2. Contexte et besoin

La végétation urbaine joue un rôle important dans la qualité de l'environnement et la régulation des températures. Sa cartographie permet de mieux comprendre sa répartition et peut soutenir les décisions en matière d'aménagement urbain.

Cependant, les résultats de la détection de la végétation peuvent varier selon les images satellites utilisées, leur résolution spatiale et les indices spectraux calculés.

Ce projet vise à comparer différentes approches de télédétection pour identifier les méthodes les plus adaptées à la cartographie et à la caractérisation des zones végétalisées de Sherbrooke.

## 3. Problématique

*But : formuler la question principale à laquelle le projet cherchera à répondre.*

Dans quelle mesure le choix du satellite, de la résolution spatiale et des indices spectraux influence-t-il l'identification et la caractérisation des zones végétalisées à Sherbrooke ?

## 4. Objectifs

*But : préciser ce que le projet doit accomplir. Indiquez un objectif général et quelques objectifs spécifiques.*

- **Objectif général :** Comparer différentes approches de télédétection pour identifier et caractériser la végétation urbaine à Sherbrooke à l'aide de Python.
  
4. Objectifs

Objectif général : Développer un programme Python permettant d'analyser et de comparer la couverture végétale des arrondissements de Sherbrooke.

- **Objectifs spécifiques :**
Identifier et évaluer les images Landsat et Sentinel-2 disponibles pour le territoire étudié.

Préparer les données satellitaires et vérifier leur qualité.

Calculer les indices spectraux NDVI et NDMI.

Comparer les résultats obtenus avec les deux satellites.

Évaluer l'influence de la résolution spatiale et des seuils de classification.

Calculer les superficies végétalisées et des indicateurs statistiques.

Produire des cartes et des tableaux comparatifs.

Justifier les choix méthodologiques et documenter les limites des résultats.

## 5. Périmètre

*But : délimiter le territoire, la période et les éléments inclus ou exclus du projet.*

- **Territoire :** ville de Sherbrooke, Québec.

- **Période envisagée :** été 2024.
- **Imagerie retenue :**Landsat 8/9 Collection 2 Level-2 et Sentinel-2 Level-2A.
- **Indices étudiés :** NDVI (indice de végétation par différence normalisée) et NDMI (indice d'humidité par différence normalisée).
- **Éléments inclus :** surfaces végétalisées détectables, comparaison des images satellites, analyse des indices spectraux et calcul d'indicateurs de végétation.
  
- **Éléments exclus :** analyse de la biodiversité, mesure directe des températures urbaines et évaluation détaillée de la santé de la végétation.

Une comparaison avec une deuxième date pourra être envisagée si les données et le temps disponible le permettent.

## 6. Résultats attendus

*But : indiquer les livrables prévus et ce qu’ils permettront de comprendre.*

analyse de la biodiversité, mesure directe des températures urbaines et évaluation détaillée de la santé de la végétation.

Une comparaison avec une deuxième date pourra être envisagée si les données et le temps disponible le permettent.

6. Résultats attendus

Le projet devra produire :

Des cartes comparatives de la végétation obtenues à partir de Landsat et Sentinel-2.

Des cartes des indices NDVI et NDMI.

Un tableau présentant les superficies végétalisées et les valeurs des indices.

Une comparaison de l'influence de la résolution spatiale et des seuils utilisés.

Une analyse des avantages et des limites de chaque approche.

Un programme Python structuré en fonctions simples et documentées.

Une documentation décrivant les données, les traitements et les vérifications effectuées.

## 7. Contraintes et questions ouvertes

*But : noter les contraintes à prendre en compte et les points qui restent à vérifier ou à décider.*

- **Contraintes :**
Respecter le délai prévu pour le projet de fin de session.

Utiliser Python pour les traitements.

Travailler avec des données libres d'accès.

Vérifier les valeurs NoData, les nuages et les systèmes de coordonnées.

Tenir compte des différences de résolution entre les satellites.

Privilégier une programmation simple, reproductible et facile à expliquer.

- **Hypothèses à vérifier :**
Des images Landsat et Sentinel-2 exploitables sont disponibles pour Sherbrooke durant l'été 2024.

Le NDVI et le NDMI apportent des informations complémentaires sur la végétation.

Les différences de résolution spatiale influencent la détection de certaines zones végétalisées.

Les images des deux satellites peuvent être comparées après une préparation appropriée.

- **Questions ouvertes :**
Quelles images sélectionner pour obtenir des conditions d'observation comparables ?

Quels seuils utiliser pour identifier la végétation ?

Comment comparer correctement les images de résolutions différentes ?

Quels indicateurs permettent de mieux caractériser les zones végétalisées ?

Comment vérifier la fiabilité des résultats obtenus ?
