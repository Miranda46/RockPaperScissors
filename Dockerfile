FROM python:3.12-slim-trixie AS base

WORKDIR /app

# Dependencias para compilar paquetes que requieran build
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

COPY pyproject.toml .
RUN ["pip", "install", "--no-cache-dir", "--upgrade", "uv"]
RUN ["uv", "sync", "-v"]

FROM base AS server

COPY src/. .
COPY weights ./weights
COPY .env .
