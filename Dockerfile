
FROM python:3.12-slim

WORKDIR /app

# Instalar biblioteca nativa do pyzbar
RUN apt-get update && apt-get install -y --no-install-recommends \
    libzbar0 \
    && rm -rf /var/lib/apt/lists/*

# Instalar uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Copiar dependências
COPY pyproject.toml uv.lock ./

# Instalar dependências Python
RUN uv sync --frozen --no-dev

# Copiar aplicação
COPY src/ ./src/

ENV PATH="/app/.venv/bin:$PATH"
ENV PYTHONPATH="/app"
ENV PYTHONUNBUFFERED=1

EXPOSE 8000

CMD ["sh", "-c", "gunicorn --bind 0.0.0.0:${PORT:-8000} src.app:app"]
