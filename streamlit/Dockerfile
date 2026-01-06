# syntax=docker/dockerfile:1

# Utiliser l'image Python 3.13 slim comme base
FROM python:3.13-slim AS builder

# Installer uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Définir le répertoire de travail
WORKDIR /app

# Copier les fichiers de dépendances
COPY pyproject.toml ./

# Installer les dépendances (sans installer le projet lui-même pour l'instant)
RUN uv sync --frozen --no-install-project || uv sync --no-install-project

# Image de production
FROM python:3.13-slim

# Installer uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Définir le répertoire de travail
WORKDIR /app

# Copier les fichiers de dépendances d'abord pour un meilleur cache
COPY pyproject.toml ./

# Copier le code de l'application
COPY . /app

# Installer toutes les dépendances et le projet en une seule étape
RUN uv sync --frozen || uv sync

# Exposer le port par défaut de Streamlit
EXPOSE 8501

# Définir les variables d'environnement pour Python
ENV PYTHONUNBUFFERED=1

# Exécuter l'application Streamlit en utilisant uv pour s'assurer que l'environnement virtuel est utilisé
CMD ["uv", "run", "streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
