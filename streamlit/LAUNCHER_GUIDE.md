# Guide des Scripts de Lancement Docker

## Vue d'ensemble

Quatre scripts de lancement sont fournis pour faciliter le démarrage de l'application Streamlit Docker :

| Script | Plateforme | Type | Usage |
|--------|-----------|------|-------|
| `start-docker.bat` | Windows | Interactif | Menu avec 4 options |
| `start-docker-simple.bat` | Windows | Simple | Lancement direct |
| `start-docker.sh` | macOS/Linux | Interactif | Menu avec 4 options |
| `start-docker-simple.sh` | macOS/Linux | Simple | Lancement direct |

---

## Windows

### Script Interactif (`start-docker.bat`)

**Lancement :**
```cmd
# Double-clic sur le fichier dans l'explorateur
# ou
start-docker.bat
```

**Menu Options :**
```
[1] Construire et Exécuter
    - Première utilisation
    - Après modifications du code
    - Reconstruit l'image Docker complète

[2] Exécuter
    - Utilise l'image existante
    - Démarrage rapide
    - Pas de rebuild

[3] Mode Développement avec Watch
    - Rechargement automatique du code
    - Pour développement actif
    - Nécessite Docker Desktop 4.24+

[4] Arrêter et Supprimer
    - Arrête les conteneurs
    - Supprime les conteneurs
    - Nettoie les ressources
```

### Script Simple (`start-docker-simple.bat`)

**Lancement :**
```cmd
# Double-clic sur le fichier
# ou
start-docker-simple.bat
```

**Comportement :**
- Construit et lance directement
- Pas de menu
- Équivalent à `docker compose up --build`

---

## macOS / Linux

### Script Interactif (`start-docker.sh`)

**Première utilisation (rendre exécutable) :**
```bash
chmod +x start-docker.sh
```

**Lancement :**
```bash
./start-docker.sh
```

**Menu Options :**
```
[1] Construire et Exécuter
    - Première utilisation
    - Après modifications du code
    - Reconstruit l'image Docker complète

[2] Exécuter
    - Utilise l'image existante
    - Démarrage rapide
    - Pas de rebuild

[3] Mode Développement avec Watch
    - Rechargement automatique du code
    - Pour développement actif
    - Nécessite Docker Desktop 4.24+

[4] Arrêter et Supprimer
    - Arrête les conteneurs
    - Supprime les conteneurs
    - Nettoie les ressources
```

### Script Simple (`start-docker-simple.sh`)

**Première utilisation (rendre exécutable) :**
```bash
chmod +x start-docker-simple.sh
```

**Lancement :**
```bash
./start-docker-simple.sh
```

**Comportement :**
- Construit et lance directement
- Pas de menu
- Équivalent à `docker compose up --build`

---

## Quand Utiliser Chaque Option

### Option 1: Construire et Exécuter
**Utilisez quand :**
- ✅ Première installation
- ✅ Vous avez modifié le code Python
- ✅ Vous avez changé les dépendances (pyproject.toml)
- ✅ L'application ne fonctionne plus correctement

**Temps :** 2-5 minutes (première fois), ~30 secondes (suivantes)

### Option 2: Exécuter
**Utilisez quand :**
- ✅ Redémarrage rapide après un arrêt
- ✅ Aucune modification du code
- ✅ Image déjà construite

**Temps :** 5-10 secondes

### Option 3: Mode Développement
**Utilisez quand :**
- ✅ Développement actif
- ✅ Rechargement à chaud lors des modifications du code
- ✅ Besoin de rechargement automatique

**Note :** Les modifications du code sont synchronisées automatiquement sans rebuild. Streamlit détecte les changements et recharge automatiquement l'application.

### Option 4: Arrêter et Supprimer
**Utilisez quand :**
- ✅ Nettoyage des conteneurs
- ✅ Libération des ressources
- ✅ Résolution de problèmes

---

## Vérifications Automatiques

Les scripts vérifient automatiquement :

1. **Docker installé** - Vérifie la commande `docker`
2. **Docker Compose disponible** - Vérifie `docker compose version`
3. **Version Docker Desktop** - Recommande 4.24+ pour watch mode

**Messages d'erreur communs :**

```
ERREUR: Docker n'est pas installé ou n'est pas dans le PATH
→ Installez Docker Desktop

ERREUR: Docker Compose n'est pas disponible
→ Mettez à jour Docker Desktop vers 4.24+
```

---

## Accès à l'Application

Une fois lancée, l'application Streamlit est accessible à :

```
http://localhost:8501
```

**Vérification rapide :**
```bash
curl http://localhost:8501
# ou ouvrez dans le navigateur
```

---

## Arrêt de l'Application

### Depuis le Terminal
- Appuyez sur `Ctrl+C`
- Ou choisissez Option 4 dans le menu interactif

### Depuis Docker Desktop
- Ouvrez Docker Desktop
- Allez dans "Containers"
- Arrêtez `streamlit-classification_exemples`

### En Ligne de Commande
```bash
docker compose down
```

---

## Dépannage

### Le script ne démarre pas (Windows)

**Problème :** "Le script ne s'exécute pas"

**Solution :**
```cmd
# Clic droit → Exécuter en tant qu'administrateur
# ou
# Ouvrez PowerShell/CMD et exécutez :
.\start-docker.bat
```

### Le script n'est pas exécutable (macOS/Linux)

**Problème :** "Permission denied"

**Solution :**
```bash
chmod +x start-docker.sh
./start-docker.sh
```

### Port 8501 déjà utilisé

**Problème :** "Port 8501 is already in use"

**Solution :**
```bash
# Arrêtez l'autre processus utilisant le port
# Windows:
netstat -ano | findstr :8501
taskkill /PID <PID> /F

# macOS/Linux:
lsof -ti:8501 | xargs kill -9
```

### Docker ne démarre pas

**Problème :** "Cannot connect to Docker daemon"

**Solution :**
1. Ouvrez Docker Desktop
2. Attendez qu'il démarre complètement
3. Relancez le script

### Watch mode ne fonctionne pas

**Problème :** "Watch mode not supported"

**Solution :**
1. Vérifiez Docker Desktop version >= 4.24
2. Mettez à jour si nécessaire
3. Utilisez Option 1 ou 2 en attendant

---

## Exemples d'Utilisation

### Développeur - Première Installation

```cmd
# Windows
start-docker.bat
→ Choisir [1] Construire et Exécuter
→ Attendre la construction
→ Ouvrir http://localhost:8501

# macOS/Linux
chmod +x start-docker.sh
./start-docker.sh
→ Choisir [1] Construire et Exécuter
→ Attendre la construction
→ Ouvrir http://localhost:8501
```

### Développeur - Développement Actif

```bash
./start-docker.sh
→ Choisir [3] Mode Développement
→ Modifier le code
→ Sauvegarder
→ Streamlit recharge automatiquement (changements visibles)
```

### Utilisateur - Utilisation Simple

```cmd
# Double-clic sur start-docker-simple.bat
→ Attendre le démarrage
→ Ouvrir http://localhost:8501
→ Utiliser l'application
→ Ctrl+C pour arrêter
```

### Formateur - Démonstration en Classe

```bash
./start-docker-simple.sh
→ Application lance automatiquement
→ Projeter http://localhost:8501
→ Démontrer les classificateurs
→ Ctrl+C à la fin du cours
```

---

## Commandes Équivalentes Manuelles

Si vous préférez les commandes manuelles :

```bash
# Construire et Exécuter
docker compose up --build

# Exécuter (image existante)
docker compose up

# Mode Développement
docker compose watch

# Arrêter et Supprimer
docker compose down

# Arrêter seulement (garder les conteneurs)
docker compose stop

# Voir les logs
docker compose logs -f

# Rebuild sans cache
docker compose build --no-cache
```

---

## Personnalisation

Les scripts peuvent être modifiés pour :

- Changer le port (modifier docker-compose.yml)
- Ajouter des variables d'environnement
- Personnaliser les messages
- Ajouter des vérifications supplémentaires

**Exemple - Modifier le port :**
```yaml
# Dans docker-compose.yml
ports:
  - "9000:8501"  # Change 9000 au port désiré

# N'oubliez pas de mettre à jour la commande CMD dans le Dockerfile
CMD ["uv", "run", "streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

---

## Fonctionnalités Spécifiques à Streamlit

### Rechargement Automatique
Streamlit détecte automatiquement les modifications de code et affiche un bouton "Rerun" dans l'interface. En mode développement Docker watch, les fichiers sont synchronisés et Streamlit recharge automatiquement.

### Cache de Données
L'application utilise `@st.cache_data` pour optimiser les performances. Le cache est préservé entre les reruns mais pas entre les redémarrages du conteneur.

### Configuration du Thème
Le thème de l'application peut être personnalisé dans `.streamlit/config.toml` sans rebuild Docker (en mode watch).

---

## Ressources Supplémentaires

- **README.md** - Guide complet d'installation
- **docker-compose.yml** - Configuration Docker Compose
- **Dockerfile** - Configuration de l'image Docker
- **.streamlit/config.toml** - Configuration Streamlit

---

## Support

En cas de problème :

1. Vérifiez que Docker Desktop est installé et en cours d'exécution
2. Vérifiez les logs : `docker compose logs`
3. Essayez un rebuild complet : Option 1 ou `docker compose build --no-cache`
4. Consultez la documentation Streamlit : https://docs.streamlit.io

---

**Dernière mise à jour :** Janvier 2026
**Version :** 1.0.0
