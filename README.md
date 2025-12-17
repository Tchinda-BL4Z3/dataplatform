# 📊 DataPlatform.py

> Une plateforme SaaS moderne pour l'analyse de données et la visualisation interactive, propulsée par Django & Pandas.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.0-092E20?style=flat&logo=django&logoColor=white)
![TailwindCSS](https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=flat&logo=tailwind-css&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-Interactive-3F4F75?style=flat&logo=plotly&logoColor=white)

## 📝 Description

**DataPlatform.py** est une application web complète permettant aux utilisateurs de transformer des fichiers CSV bruts en insights visuels.
Conçue avec une architecture **MVT (Model-View-Template)**, elle combine la puissance de calcul de **Pandas** avec la flexibilité de **Django**. L'interface utilisateur est rendue dynamique grâce à **HTMX** (pour une expérience sans rechargement de page) et **Plotly.js** pour la visualisation.

## 🚀 Fonctionnalités Clés

*   **🏠 Landing Page Moderne :** Page de présentation "vitrine" responsive et attrayante.
*   **🔒 Authentification Complète :** Système d'inscription, de connexion et de déconnexion sécurisé.
*   **📂 Gestion de Fichiers (SaaS) :**
    *   Upload de fichiers CSV.
    *   Tableau de bord personnel (Dashboard) pour chaque utilisateur.
    *   Suppression et réouverture des analyses passées.
*   **⚡ Analyse Automatique :**
    *   Calcul instantané des statistiques (lignes, colonnes, valeurs manquantes).
    *   Aperçu des données sous forme de tableau stylisé.
*   **📈 Visualisation Interactive :**
    *   Génération de graphiques dynamiques (Zoom, Pan, Export PNG).
    *   Support de multiples types : **Lignes, Barres, Histogrammes, Nuages de points, Camemberts**.
    *   Configuration des axes X et Y en temps réel via HTMX.
*   **🎨 UI/UX Soignée :** Interface propre utilisant Tailwind CSS.

## 🛠️ Stack Technique

### Backend
*   **Python 3** : Langage principal.
*   **Django 5** : Framework Web robuste.
*   **Pandas & NumPy** : Manipulation et nettoyage de données.
*   **SQLite** : Base de données (facilement migratable vers PostgreSQL).

### Frontend
*   **HTML5 / Django Templates** : Structure sémantique.
*   **Tailwind CSS** : Design utility-first et responsive.
*   **HTMX** : Interactions AJAX déclaratives (sans écrire de JS complexe).
*   **Plotly.js** : Moteur de rendu graphique côté client.

## 💻 Installation et Démarrage

Suivez ces étapes pour lancer le projet localement :

### 1. Cloner le projet
```bash
git clone https://github.com/Tchinda-BL4Z3/dataplatform.git
cd dataplatform
```

2. Créer un environnement virtuel
Il est recommandé d'isoler les dépendances du projet.
Sur Windows :
```
Bash
python -m venv venv
venv\Scripts\activate
```
Sur Mac / Linux :
```
Bash
python3 -m venv venv
source venv/bin/activate
```
3. Installer les dépendances
```
Bash
pip install django pandas plotly django-htmx
# OU si le fichier requirements.txt existe :
# pip install -r requirements.txt
```
4. Configurer la Base de Données
Appliquez les migrations pour créer les tables (Utilisateurs, Fichiers, etc.).
```
Bash
python manage.py makemigrations
python manage.py migrate
```
5. Lancer le serveur
```
Bash
python manage.py runserver
```
Rendez-vous sur http://127.0.0.1:8000/ pour voir le résultat ! 🚀
📂 Structure du Projet
```
Text
data_platform/
├── manage.py             # Script de gestion Django
├── db.sqlite3            # Base de données locale
├── requirements.txt      # Liste des librairies
├── config/               # Configuration globale
│   ├── settings.py
│   └── urls.py
└── core/                 # Cœur de l'application
    ├── models.py         # Modèles (DataFile, User)
    ├── views.py          # Logique (Auth, Upload, Dashboard)
    ├── forms.py          # Formulaires (Upload, SignUp)
    ├── services/         # Logique Métier
    │   └── analyzer.py   # Pandas & Plotly logic
    └── templates/        # Fichiers HTML
        ├── base.html     # Layout principal
        ├── core/         # Landing, Home, Dashboard
        └── registration/ # Login, Signup
```

👤 Auteur
```
Projet développé par [TCHINDA FOGANG Pierre Legrand].
```
N'hésitez pas à ouvrir une issue pour toute suggestion d'amélioration !
```
Code
```
### N'oubliez pas cette dernière étape !

Pour que la section "Installation" du README fonctionne, générez le fichier `requirements.txt` avec la commande suivante dans votre terminal :

```bash
pip freeze > requirements.txt