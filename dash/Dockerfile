# syntax=docker/dockerfile:1

# Use Python 3.13 slim image as base
FROM python:3.13-slim AS builder

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Set working directory
WORKDIR /app

# Copy dependency files
COPY pyproject.toml uv.lock ./

# Install dependencies (without installing the project itself yet)
RUN uv sync --frozen --no-install-project

# Production image
FROM python:3.13-slim

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Set working directory
WORKDIR /app

# Copy dependency files first for better caching
COPY pyproject.toml uv.lock ./

# Copy application code
COPY . /app

# Install all dependencies and the project in one step
RUN uv sync --frozen

# Expose Dash default port
EXPOSE 8050

# Run the application using uv to ensure virtual environment is used
CMD ["uv", "run", "python", "app.py"]
