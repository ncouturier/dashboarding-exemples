@echo off
REM Simple launcher - Just builds and runs the application

echo Starting Exemples de Classification...
echo.

docker compose up --build

echo.
echo Application stopped. Press any key to exit.
pause >nul
