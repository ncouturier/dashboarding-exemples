# Guide des Scripts de Lancement Docker

## Vue d'ensemble

Quatre scripts de lancement sont fournis pour faciliter le démarrage de l'application Docker :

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
[1] Build and Run
    - Première utilisation
    - Après modifications du code
    - Reconstruit l'image Docker complète

[2] Run
    - Utilise l'image existante
    - Démarrage rapide
    - Pas de rebuild

[3] Development Mode with Watch
    - Rechargement automatique du code
    - Pour développement actif
    - Nécessite Docker Desktop 4.24+

[4] Stop and Remove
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
[1] Build and Run
    - Première utilisation
    - Après modifications du code
    - Reconstruit l'image Docker complète

[2] Run
    - Utilise l'image existante
    - Démarrage rapide
    - Pas de rebuild

[3] Development Mode with Watch
    - Rechargement automatique du code
    - Pour développement actif
    - Nécessite Docker Desktop 4.24+

[4] Stop and Remove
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

### Option 1: Build and Run
**Utilisez quand :**
- ✅ Première installation
- ✅ Vous avez modifié le code Python
- ✅ Vous avez changé les dépendances (pyproject.toml)
- ✅ L'application ne fonctionne plus correctement

**Temps :** 2-5 minutes (première fois), ~30 secondes (suivantes)

### Option 2: Run
**Utilisez quand :**
- ✅ Redémarrage rapide après un arrêt
- ✅ Aucune modification du code
- ✅ Image déjà construite

**Temps :** 5-10 secondes

### Option 3: Development Mode
**Utilisez quand :**
- ✅ Développement actif
- ✅ Rechargement à chaud lors des modifications du code
- ✅ Besoin de rechargement automatique

**Note :** Les modifications du code sont synchronisées automatiquement sans rebuild

### Option 4: Stop and Remove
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
ERROR: Docker is not installed or not in PATH
→ Installez Docker Desktop

ERROR: Docker Compose is not available
→ Mettez à jour Docker Desktop vers 4.24+
```

---

## Accès à l'Application

Une fois lancée, l'application est accessible à :

```
http://localhost:8050
```

**Vérification rapide :**
```bash
curl http://localhost:8050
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
- Arrêtez `classification_exemples`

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

### Port 8050 déjà utilisé

**Problème :** "Port 8050 is already in use"

**Solution :**
```bash
# Arrêtez l'autre processus utilisant le port
# Windows:
netstat -ano | findstr :8050
taskkill /PID <PID> /F

# macOS/Linux:
lsof -ti:8050 | xargs kill -9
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
→ Choisir [1] Build and Run
→ Attendre la construction
→ Ouvrir http://localhost:8050

# macOS/Linux
chmod +x start-docker.sh
./start-docker.sh
→ Choisir [1] Build and Run
→ Attendre la construction
→ Ouvrir http://localhost:8050
```

### Développeur - Développement Actif

```bash
./start-docker.sh
→ Choisir [3] Development Mode
→ Modifier le code
→ Sauvegarder
→ Rafraîchir le navigateur (changements visibles)
```

### Utilisateur - Utilisation Simple

```cmd
# Double-clic sur start-docker-simple.bat
→ Attendre le démarrage
→ Ouvrir http://localhost:8050
→ Utiliser l'application
→ Ctrl+C pour arrêter
```

### Formateur - Démonstration en Classe

```bash
./start-docker-simple.sh
→ Application lance automatiquement
→ Projeter http://localhost:8050
→ Démontrer les classificateurs
→ Ctrl+C à la fin du cours
```

---

## Commandes Équivalentes Manuelles

Si vous préférez les commandes manuelles :

```bash
# Build and Run
docker compose up --build

# Run (existing image)
docker compose up

# Development Mode
docker compose watch

# Stop and Remove
docker compose down

# Stop only (keep containers)
docker compose stop

# View logs
docker compose logs -f

# Rebuild without cache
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
  - "9000:8050"  # Change 9000 au port désiré
```

---

## Ressources Supplémentaires

- **README.md** - Guide complet d'installation
- **docs/DOCKER_TESTING_GUIDE.md** - Guide de test Docker détaillé
- **docker-compose.yml** - Configuration Docker Compose
- **Dockerfile** - Configuration de l'image Docker

---

## Support

En cas de problème :

1. Vérifiez que Docker Desktop est installé et en cours d'exécution
2. Consultez le **DOCKER_TESTING_GUIDE.md**
3. Vérifiez les logs : `docker compose logs`
4. Essayez un rebuild complet : Option 1 ou `docker compose build --no-cache`

---

**Dernière mise à jour :** Octobre 2025
**Version :** 1.0.0
