#!/bin/bash
# Exemples de Classification - Lanceur Docker macOS/Linux
# Ce script démarre l'application en utilisant Docker Compose

echo "========================================"
echo " Exemples de Classification (Shiny for Python)"
echo " Lanceur Docker Compose"
echo "========================================"
echo

# Vérifier si Docker est installé
if ! command -v docker &> /dev/null; then
    echo "ERREUR: Docker n'est pas installé ou n'est pas dans le PATH"
    echo "Veuillez installer Docker Desktop depuis: https://www.docker.com/products/docker-desktop"
    exit 1
fi

# Vérifier si Docker Compose est disponible
if ! docker compose version &> /dev/null; then
    echo "ERREUR: Docker Compose n'est pas disponible"
    echo "Veuillez mettre à jour Docker Desktop vers la version 4.24 ou ultérieure"
    exit 1
fi

echo "Docker est installé et prêt!"
echo

# Demander à l'utilisateur quel mode utiliser
echo "Sélectionnez le mode de lancement:"
echo "[1] Construire et Exécuter (première fois ou après des modifications du code)"
echo "[2] Exécuter (utiliser l'image existante)"
echo "[3] Mode Développement avec Watch (rechargement automatique lors des modifications de fichiers)"
echo "[4] Arrêter et Supprimer les conteneurs"
echo
read -p "Entrez votre choix (1-4): " MODE

case $MODE in
    1)
        echo
        echo "Construction et démarrage de l'application..."
        echo "Cela peut prendre quelques minutes lors de la première exécution."
        echo
        docker compose up --build
        ;;
    2)
        echo
        echo "Démarrage de l'application..."
        echo
        docker compose up
        ;;
    3)
        echo
        echo "Démarrage en Mode Développement avec Watch..."
        echo "L'application se rechargera automatiquement lorsque vous enregistrez des modifications."
        echo "Appuyez sur Ctrl+C pour arrêter."
        echo
        docker compose watch
        ;;
    4)
        echo
        echo "Arrêt et suppression des conteneurs..."
        echo
        docker compose down
        echo
        echo "Conteneurs arrêtés et supprimés."
        exit 0
        ;;
    *)
        echo
        echo "Choix invalide. Veuillez relancer le script et sélectionner 1-4."
        exit 1
        ;;
esac

echo
echo
echo "========================================"
echo "Application arrêtée"
echo "========================================"
echo
echo "Pour redémarrer, relancez ce script."
echo "L'application est accessible sur: http://localhost:8000"
