#!/bin/bash
# Exemples de Classification - macOS/Linux Docker Launcher
# This script starts the application using Docker Compose

echo "========================================"
echo " Exemples de Classification"
echo " Docker Compose Launcher"
echo "========================================"
echo

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "ERROR: Docker is not installed or not in PATH"
    echo "Please install Docker Desktop from: https://www.docker.com/products/docker-desktop"
    exit 1
fi

# Check if Docker Compose is available
if ! docker compose version &> /dev/null; then
    echo "ERROR: Docker Compose is not available"
    echo "Please update Docker Desktop to version 4.24 or later"
    exit 1
fi

echo "Docker is installed and ready!"
echo

# Ask user which mode to use
echo "Select launch mode:"
echo "[1] Build and Run (first time or after code changes)"
echo "[2] Run (use existing image)"
echo "[3] Development Mode with Watch (auto-reload on file changes)"
echo "[4] Stop and Remove containers"
echo
read -p "Enter your choice (1-4): " MODE

case $MODE in
    1)
        echo
        echo "Building and starting the application..."
        echo "This may take a few minutes on first run."
        echo
        docker compose up --build
        ;;
    2)
        echo
        echo "Starting the application..."
        echo
        docker compose up
        ;;
    3)
        echo
        echo "Starting in Development Mode with Watch..."
        echo "The application will auto-reload when you save changes."
        echo "Press Ctrl+C to stop."
        echo
        docker compose watch
        ;;
    4)
        echo
        echo "Stopping and removing containers..."
        echo
        docker compose down
        echo
        echo "Containers stopped and removed."
        exit 0
        ;;
    *)
        echo
        echo "Invalid choice. Please run the script again and select 1-4."
        exit 1
        ;;
esac

echo
echo
echo "========================================"
echo "Application stopped"
echo "========================================"
echo
echo "To restart, run this script again."
