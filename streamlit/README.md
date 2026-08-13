# Exemples de Classification (Streamlit)

Application Streamlit interactive pour explorer les algorithmes de classification automatique.

## Présentation

**Exemples de Classification** est une application web éducative qui permet aux utilisateurs de visualiser et comparer différents algorithmes de classification. Construite avec Streamlit et scikit-learn, elle offre un environnement interactif pour comprendre comment les classificateurs créent des frontières de décision sur divers jeux de données synthétiques.

### Fonctionnalités

- **10 algorithmes de classification** : Découvrez les plus proches voisins, SVM linéaire, SVM RBF, processus gaussien, arbre de décision, forêt aléatoire, réseau de neurones, AdaBoost, Naive Bayes et QDA.
- **3 jeux de données synthétiques** : Lunes, cercles et données linéairement séparables avec des paramètres configurables.
- **Contrôles interactifs** : Ajustez le niveau de bruit, le nombre d'échantillons et la graine.
- **Mise à jour continue** : Les frontières de décision se recalculent au fil de vos ajustements, sans validation ; chaque tuile s'affiche dès que son résultat est prêt, à position fixe.
- **Score par classificateur** : Chaque tuile porte la proportion de points de l'ensemble de test correctement classés.
- **Mise en cache intelligente** : Optimisation des performances avec le système de cache de Streamlit.
- **Objectif pédagogique** : Comprenez le comportement des algorithmes grâce à des expérimentations pratiques.

## Prérequis

- **Docker Desktop 4.24+** (inclut Docker Compose 2.22.0+)
- ou : **Python 3.13+** avec **uv** installé

## Démarrage Rapide (Docker)

### Option 1: Utiliser les Scripts de Lancement (Recommandé)

**Windows :**
```cmd
# Double-cliquez sur le fichier ou exécutez dans le terminal :
start-docker.bat

# Ou pour un lancement simple sans menu :
start-docker-simple.bat
```

**macOS / Linux :**
```bash
# Rendez le script exécutable (une seule fois)
chmod +x start-docker.sh

# Lancez le script
./start-docker.sh

# Ou pour un lancement simple sans menu :
./start-docker-simple.sh
```

Le script interactif offre 4 options :
1. **Construire et Exécuter** - Première utilisation ou après modifications du code
2. **Exécuter** - Utilise l'image existante (démarrage rapide)
3. **Mode Développement** - Mode développement avec rechargement automatique
4. **Arrêter** - Arrêter et supprimer les conteneurs

### Option 2: Commandes Docker Manuelles

```bash
# Cloner le dépôt
git clone <repository-url>
cd classification_exemples/streamlit

# Construire et lancer avec Docker Compose
docker compose up --build

# Accéder à l'application sur http://localhost:8501
```

### Mode Développement avec Rechargement Automatique

Pour développer avec rechargement automatique du code :

```bash
# Démarrer en mode "watch" (nécessite Docker Desktop 4.24+)
docker compose watch

# L'application rechargera automatiquement lors de la sauvegarde des fichiers
```

## Développement local (sans Docker)

Si vous préférez exécuter sans Docker :

```bash
# Assurez-vous d'avoir uv installé
# Installation : https://docs.astral.sh/uv/

# Synchroniser les dépendances
uv sync

# Activer l'environnement virtuel
source .venv/bin/activate  # Sur macOS/Linux
# ou
.venv\Scripts\activate     # Sur Windows

# Lancer l'application
streamlit run app.py

# Accéder à http://localhost:8501
```

## Flux de Développement

### Lancer les tests

```bash
# Avec Docker
docker compose run --rm app pytest

# En local
uv run pytest
```

### Vérification de types

```bash
# Avec Docker
docker compose run --rm app mypy .

# En local
uv run mypy .
```

### Formatage du code

```bash
# Formater le code avec Black
uv run black .

# Trier les imports avec isort
uv run isort .
```

### Installer les dépendances de développement

```bash
# Installer les dépendances de développement
uv sync --all-extras
```

## Structure du projet

```
classification_exemples/streamlit/
  app.py                 # Application Streamlit principale
  classifiers.py         # Définitions des classificateurs avec hyperparamètres
  datasets.py            # Fonctions de génération de jeux de données
  visualizations.py      # Fonctions de visualisation Plotly
  tests/                 # Suite de tests
    test_datasets.py
    test_classifiers.py
    test_app.py
  .streamlit/            # Configuration Streamlit
    config.toml          # Thème et paramètres
  pyproject.toml         # Dépendances et configuration du projet
  Dockerfile             # Configuration Docker
  docker-compose.yml     # Docker Compose
  README.md              # Ce fichier
```

## Configuration

### Version de Python

Ce projet nécessite Python 3.13+. La version est spécifiée dans :
- `pyproject.toml` : `requires-python = ">=3.13"`

### Dépendances

Dépendances principales :
- **streamlit** : Framework web pour applications interactives
- **plotly** : Bibliothèque de visualisation
- **scikit-learn** : Algorithmes de machine learning
- **numpy**, **pandas** : Manipulation de données

Dépendances de développement :
- **pytest** : Cadre de tests
- **mypy** : Vérification statique des types
- **black**, **isort** : Formatage de code

### Personnalisation du Thème

Le thème de l'application peut être personnalisé dans `.streamlit/config.toml` :
- Couleur principale : `#0066cc`
- Couleur de fond : `#f8f9fa`
- Couleur de fond secondaire : `#ffffff`

## Utilisation

1. **Sélectionner un jeu de données** : Choisissez entre Lunes, Cercles ou Séparable linéairement
2. **Ajuster les paramètres** :
   - Niveau de bruit : Contrôle la difficulté de séparation des classes
   - Nombre d'échantillons : Nombre de points à générer
   - Graine : Détermine le jeu de données, sa répartition en ensembles et
     l'ajustement des sept classificateurs stochastiques ; les trois classificateurs
     déterministes n'en dépendent pas
3. **Observer** : Les visualisations se mettent à jour d'elles-mêmes au fil de vos ajustements
4. **Voir les résultats** : Observez comment chaque classificateur crée des frontières de décision
5. **Expérimenter** : Testez différentes combinaisons pour comprendre le comportement des algorithmes

## Différences avec la version Dash

Cette version Streamlit présente quelques différences par rapport à la version Dash :
- **Framework** : Utilise Streamlit au lieu de Dash pour une expérience plus simple
- **Port** : S'exécute sur le port 8501 au lieu de 8050
- **Mise en cache** : Utilise le système de cache natif de Streamlit (`@st.cache_data`)
- **Interface** : Interface utilisateur légèrement différente mais fonctionnalités identiques
- **Performance** : Optimisations grâce au cache Streamlit pour des recalculs plus rapides

## Remerciements

Inspiré de l'[exemple de comparaison de classificateurs scikit-learn](https://scikit-learn.org/stable/auto_examples/classification/plot_classifier_comparison.html).
