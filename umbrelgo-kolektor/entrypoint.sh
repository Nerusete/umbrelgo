#!/bin/sh
set -eu

POSTGRES_PASSWORD="$(cat /run/secrets/postgres_password)"
KOLEKTOR_SECRET_KEY="$(cat /run/secrets/secret_key)"
export KOLEKTOR_SECRET_KEY
export KOLEKTOR_DATABASE_URL="postgresql+psycopg://kolektor:${POSTGRES_PASSWORD}@db:5432/kolektor"

if [ "${1:-}" = "worker" ]; then
  exec python -m app.worker
fi

exec uvicorn app.main:app --host 0.0.0.0 --port 8000 --proxy-headers --forwarded-allow-ips '*'
