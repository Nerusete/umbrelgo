# Imagen adaptada: fuente oficial fijada a un commit concreto.
FROM --platform=$BUILDPLATFORM node:22-alpine AS frontend
RUN apk add --no-cache git python3
WORKDIR /src
RUN git clone https://github.com/marinfrankovic/Kolektor.git Kolektor \
    && cd Kolektor \
    && git checkout 9cef3481ba3607316f92718814149b59b565551c
COPY patches/add-spanish.py /tmp/add-spanish.py
RUN python3 /tmp/add-spanish.py /src/Kolektor
WORKDIR /src/Kolektor/frontend
RUN npm ci --no-audit --no-fund && npm run build

FROM python:3.12-slim AS runtime
LABEL org.opencontainers.image.title="Kolektor" \
      org.opencontainers.image.description="Gestor autoalojado de colecciones numismáticas en español" \
      org.opencontainers.image.source="https://github.com/Nerusete/umbrelgo" \
      org.opencontainers.image.licenses="MIT"

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1

RUN apt-get update && apt-get install -y --no-install-recommends \
        libglib2.0-0 libgomp1 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY --from=frontend /src/Kolektor/backend/requirements.txt ./requirements.txt
RUN pip install -r requirements.txt
COPY --from=frontend /src/Kolektor/backend/app ./app
COPY --from=frontend /src/Kolektor/frontend/dist ./static
COPY entrypoint.sh /usr/local/bin/umbrelgo-entrypoint
RUN chmod 755 /usr/local/bin/umbrelgo-entrypoint \
    && useradd --system --create-home --uid 10001 kolektor \
    && mkdir -p /data/media \
    && chown -R kolektor:kolektor /data /app

USER kolektor
EXPOSE 8000
ENTRYPOINT ["/usr/local/bin/umbrelgo-entrypoint"]
