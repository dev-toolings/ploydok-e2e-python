# Catalogue Python

Catalogue JSON de démonstration pour un configurateur de MacBook Air. Les modèles et les prix en centimes sont des données de test.

Ce dépôt public temporaire sert à tester le déploiement depuis GitHub dans Ploydok.

## Installation

[Le serveur](catalog.py) utilise uniquement la bibliothèque standard de Python. Sélectionner le [Dockerfile](Dockerfile) à la racine, le port `8080` et le contrôle de santé `/health`. Aucune variable obligatoire.

## Utilisation

Lire `GET /v1/catalog` pour la liste ou `GET /v1/models/air-13` pour une fiche. `GET /v1/models/absent` doit renvoyer 404.

## Vérification

`python3 -B -m unittest -v` vérifie les modèles, le cas absent et la réponse de santé.

Aucun workflow de CI n’est configuré dans ce dépôt.
