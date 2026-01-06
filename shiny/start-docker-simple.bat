@echo off
REM Lanceur simple - Construit et exécute simplement l'application

echo Démarrage des Exemples de Classification (Shiny for Python)...
echo.
echo L'application sera accessible sur: http://localhost:8000
echo.

docker compose up --build

echo.
echo Application arrêtée. Appuyez sur une touche pour quitter.
pause >nul
