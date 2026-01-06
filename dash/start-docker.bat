@echo off
REM Exemples de Classification - Windows Docker Launcher
REM This script starts the application using Docker Compose

echo ========================================
echo  Exemples de Classification
echo  Docker Compose Launcher
echo ========================================
echo.

REM Check if Docker is installed
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Docker is not installed or not in PATH
    echo Please install Docker Desktop from: https://www.docker.com/products/docker-desktop
    pause
    exit /b 1
)

REM Check if Docker Compose is available
docker compose version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Docker Compose is not available
    echo Please update Docker Desktop to version 4.24 or later
    pause
    exit /b 1
)

echo Docker is installed and ready!
echo.

REM Ask user which mode to use
echo Select launch mode:
echo [1] Build and Run (first time or after code changes)
echo [2] Run (use existing image)
echo [3] Development Mode with Watch (auto-reload on file changes)
echo [4] Stop and Remove containers
echo.
set /p MODE="Enter your choice (1-4): "

if "%MODE%"=="1" goto BUILD_RUN
if "%MODE%"=="2" goto RUN
if "%MODE%"=="3" goto WATCH
if "%MODE%"=="4" goto STOP
goto INVALID

:BUILD_RUN
echo.
echo Building and starting the application...
echo This may take a few minutes on first run.
echo.
docker compose up --build
goto END

:RUN
echo.
echo Starting the application...
echo.
docker compose up
goto END

:WATCH
echo.
echo Starting in Development Mode with Watch...
echo The application will auto-reload when you save changes.
echo Press Ctrl+C to stop.
echo.
docker compose watch
goto END

:STOP
echo.
echo Stopping and removing containers...
echo.
docker compose down
echo.
echo Containers stopped and removed.
goto PAUSE_END

:INVALID
echo.
echo Invalid choice. Please run the script again and select 1-4.
goto PAUSE_END

:END
echo.
echo.
echo ========================================
echo Application stopped
echo ========================================
echo.
echo To restart, run this script again.
goto PAUSE_END

:PAUSE_END
echo.
pause
exit /b 0
