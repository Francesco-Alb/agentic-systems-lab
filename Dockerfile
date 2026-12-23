# Python 3.13 on Debian 13 (Trixie), slim image.
FROM python:3.13-slim-trixie

# Working directory inside the container.
WORKDIR /workspace

#=== Install dependencies ===

# Install Git because VS Code uses it for source control integration.
# Slim Python images do not necessarily include Git.
RUN apt-get update \
    && apt-get install -y --no-install-recommends git \
    && rm -rf /var/lib/apt/lists/*

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        git \
        iproute2 \
        procps \
    && rm -rf /var/lib/apt/lists/*

# Install uv.
RUN pip install --no-cache-dir uv

# === Virtual environment setup ===

# Keep the Linux virtual environment outside the mounted project folder.
# This prevents conflicts with the Windows .venv.
ENV UV_PROJECT_ENVIRONMENT=/opt/venv

# Make executables from the virtual environment directly accessible.
ENV PATH="/opt/venv/bin:$PATH"

# === Project setup ===

# Copy dependency metadata first.
# Docker can reuse this layer when source code changes
# but dependencies remain unchanged.
COPY pyproject.toml uv.lock README.md ./

# Install dependencies without installing the project itself.
RUN uv sync --frozen --no-install-project

# Copy the project source code.
COPY src/ src/

# Install the project into the virtual environment.
RUN uv sync --frozen