# ── Production Dockerfile (FastAPI Backend) ──────────────────
# Railway deploys from the root Dockerfile by default.
FROM python:3.11-slim AS base

# System dependencies for psycopg2, OpenCV, and InsightFace
RUN apt-get update && apt-get install -y --no-install-recommends \
    libpq-dev \
    libgl1 \
    libglib2.0-0 \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Install Python dependencies (cached layer)
COPY requirements.txt .
RUN pip install --no-cache-dir setuptools cython numpy==1.26.4
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create data directory for FAISS indices
RUN mkdir -p /app/data

# Railway injects PORT env var — default to 8000
ENV PORT=8000
EXPOSE ${PORT}

# Start script: run migrations then launch uvicorn
# Railway provides DATABASE_URL and PORT automatically
CMD ["sh", "-c", "python -m alembic upgrade head && python -m uvicorn src.main:app --host 0.0.0.0 --port ${PORT}"]
