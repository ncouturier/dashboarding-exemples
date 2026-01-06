@echo off
REM Exemples de Classification - Lanceur Docker Windows
REM Ce script démarre l'application en utilisant Docker Compose

echo ========================================
echo  Exemples de Classification (Shiny for Python)
echo  Lanceur Docker Compose
echo ========================================
echo.

REM Vérifier si Docker est installé
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERREUR: Docker n'est pas installé ou n'est pas dans le PATH
    echo Veuillez installer Docker Desktop depuis: https://www.docker.com/products/docker-desktop
    pause
    exit /b 1
)

REM Vérifier si Docker Compose est disponible
docker compose version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERREUR: Docker Compose n'est pas disponible
    echo Veuillez mettre à jour Docker Desktop vers la version 4.24 ou ultérieure
    pause
    exit /b 1
)

echo Docker est installé et prêt!
echo.

REM Demander à l'utilisateur quel mode utiliser
echo Sélectionnez le mode de lancement:
echo [1] Construire et Exécuter (première fois ou après des modifications du code)
echo [2] Exécuter (utiliser l'image existante)
echo [3] Mode Développement avec Watch (rechargement automatique lors des modifications de fichiers)
echo [4] Arrêter et Supprimer les conteneurs
echo.
set /p MODE="Entrez votre choix (1-4): "

if "%MODE%"=="1" goto BUILD_RUN
if "%MODE%"=="2" goto RUN
if "%MODE%"=="3" goto WATCH
if "%MODE%"=="4" goto STOP
goto INVALID

:BUILD_RUN
echo.
echo Construction et démarrage de l'application...
echo Cela peut prendre quelques minutes lors de la première exécution.
echo.
docker compose up --build
goto END

:RUN
echo.
echo Démarrage de l'application...
echo.
docker compose up
goto END

:WATCH
echo.
echo Démarrage en Mode Développement avec Watch...
echo L'application se rechargera automatiquement lorsque vous enregistrez des modifications.
echo Appuyez sur Ctrl+C pour arrêter.
echo.
docker compose watch
goto END

:STOP
echo.
echo Arrêt et suppression des conteneurs...
echo.
docker compose down
echo.
echo Conteneurs arrêtés et supprimés.
goto PAUSE_END

:INVALID
echo.
echo Choix invalide. Veuillez relancer le script et sélectionner 1-4.
goto PAUSE_END

:END
echo.
echo.
echo ========================================
echo Application arrêtée
echo ========================================
echo.
echo Pour redémarrer, relancez ce script.
echo L'application est accessible sur: http://localhost:8000
goto PAUSE_END

:PAUSE_END
echo.
pause
exit /b 0
