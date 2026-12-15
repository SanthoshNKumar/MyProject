#!/usr/bin/env bash
# Builds the calculator-db image and starts the container using values from .env.
# Run from anywhere:  bash db_postgres/entrypoint.sh
set -euo pipefail

cd "$(dirname "$0")"

if [ ! -f .env ]; then
  echo ".env not found in $(pwd)" >&2
  exit 1
fi

# Load IMAGE, NAME, VOLUME, PORT (and the POSTGRES_* values) from .env.
set -a
# shellcheck disable=SC1090
source <(tr -d '\r' < .env)
set +a

: "${IMAGE:?IMAGE is not set in .env}"
: "${NAME:?NAME is not set in .env}"
: "${VOLUME:?VOLUME is not set in .env}"
: "${PORT:?PORT is not set in .env}"

# Use podman if present, otherwise docker.
if command -v podman >/dev/null 2>&1; then
  ENGINE=podman
elif command -v docker >/dev/null 2>&1; then
  ENGINE=docker
else
  echo "Neither podman nor docker was found on PATH." >&2
  exit 1
fi

echo "==> Building image $IMAGE with $ENGINE"
"$ENGINE" build -t "$IMAGE" .

echo "==> Removing old container (if any)"
"$ENGINE" rm -f "$NAME" >/dev/null 2>&1 || true

echo "==> Starting container $NAME"
"$ENGINE" run -d \
  --name "$NAME" \
  --env-file .env \
  -p "127.0.0.1:${PORT}:5432" \
  -v "${VOLUME}:/var/lib/postgresql/data" \
  --restart unless-stopped \
  "$IMAGE"

echo "==> Done. Logs: $ENGINE logs -f $NAME"
