FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

# Install Python dependencies in a cache-friendly layer.
COPY requirements.txt ./
RUN python -m pip install --upgrade pip \
    && python -m pip install -r requirements.txt

# Copy application source. Runtime data is excluded by .dockerignore.
COPY . .

# STATIC_ROOT is built into the image; SQLite and uploads use persistent volumes.
RUN mkdir -p /app/data /app/media /app/staticfiles \
    && python manage.py collectstatic --noinput \
    && addgroup --system django \
    && adduser --system --ingroup django django \
    && chown -R django:django /app

ENV DJANGO_DB_PATH=/app/data/db.sqlite3

VOLUME ["/app/data", "/app/media"]

USER django

EXPOSE 8000

CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "3", "--access-logfile", "-", "--error-logfile", "-"]
