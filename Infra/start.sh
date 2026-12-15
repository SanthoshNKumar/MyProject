#!/usr/bin/env bash
# Builds and runs the stack defined in docker-compose.yml, using values from Infra/.env.
#
#   ./start.sh          build and start everything (detached)
#   ./start.sh down     stop and remove the containers (keeps the data volume)
#   ./start.sh logs     follow the logs
#   ./start.sh ps       show the services
set -euo pipefail

cd "$(dirname "$0")"

REQUIRED_VARS=(IMAGE CONTAINER_NAME VOLUME PORT POSTGRES_USER POSTGRES_PASSWORD POSTGRES_DB)

# ---- .env checks -----------------------------------------------------------
if [ ! -f .env ]; then
  echo "Missing $(pwd)/.env" >&2
  exit 1
fi

# Read .env (strip Windows \r) without exporting it to compose; compose reads .env itself.
set -a
# shellcheck disable=SC1090
source <(tr -d '\r' < .env)
set +a

missing=()
for var in "${REQUIRED_VARS[@]}"; do
  [ -n "${!var:-}" ] || missing+=("$var")
done
if [ ${#missing[@]} -gt 0 ]; then
  echo "These values are empty or missing in .env: ${missing[*]}" >&2
  exit 1
fi

# ---- pick a compose tool ---------------------------------------------------
if command -v podman-compose >/dev/null 2>&1; then
  COMPOSE=(podman-compose)          # talks to podman directly, no API socket needed
  ENGINE=podman
elif command -v podman >/dev/null 2>&1 && podman compose version >/dev/null 2>&1; then
  COMPOSE=(podman compose)          # forwards to docker-compose, needs the podman socket
  ENGINE=podman
elif command -v docker >/dev/null 2>&1 && docker compose version >/dev/null 2>&1; then
  COMPOSE=(docker compose)
  ENGINE=docker
elif command -v docker-compose >/dev/null 2>&1; then
  COMPOSE=(docker-compose)
  ENGINE=docker
else
  echo "No compose tool found. Install one, e.g.: sudo apt install podman-compose" >&2
  exit 1
fi

# ---- commands --------------------------------------------------------------
case "${1:-up}" in
  up)
    # A container left over from another script/tool with the same name would block startup.
    "$ENGINE" rm -f "$CONTAINER_NAME" >/dev/null 2>&1 || true

    echo "==> Starting stack with: ${COMPOSE[*]}"
    "${COMPOSE[@]}" up -d --build

    echo "==> Done."
    echo "    UI:    http://localhost:3000"
    echo "    API:   http://localhost:8083"
    echo "    DB:    127.0.0.1:${PORT}"
    echo "    Logs:  ./start.sh logs"
    ;;
  down)
    "${COMPOSE[@]}" down
    ;;
  logs)
    "${COMPOSE[@]}" logs -f
    ;;
  ps)
    "${COMPOSE[@]}" ps
    ;;
  *)
    echo "Usage: $0 [up|down|logs|ps]" >&2
    exit 1
    ;;
esac
