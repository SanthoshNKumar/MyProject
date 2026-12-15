#!/usr/bin/env bash
# Stops and removes the containers and network started by start.sh.
# The database volume is kept, so your data survives.
#
#   ./stop.sh            stop and remove containers
#   ./stop.sh --volumes  also delete the database volume (asks to confirm)
set -euo pipefail

cd "$(dirname "$0")"

# ---- pick a compose tool (same order as start.sh) --------------------------
if command -v podman-compose >/dev/null 2>&1; then
  COMPOSE=(podman-compose)
elif command -v podman >/dev/null 2>&1 && podman compose version >/dev/null 2>&1; then
  COMPOSE=(podman compose)
elif command -v docker >/dev/null 2>&1 && docker compose version >/dev/null 2>&1; then
  COMPOSE=(docker compose)
elif command -v docker-compose >/dev/null 2>&1; then
  COMPOSE=(docker-compose)
else
  echo "No compose tool found." >&2
  exit 1
fi

case "${1:-}" in
  "")
    echo "==> Stopping stack with: ${COMPOSE[*]}"
    "${COMPOSE[@]}" down
    echo "==> Stopped. Data volume kept."
    ;;
  --volumes|-v)
    read -r -p "This DELETES the database data. Type 'yes' to continue: " answer
    if [ "$answer" != "yes" ]; then
      echo "Cancelled."
      exit 0
    fi
    echo "==> Stopping stack and removing volumes with: ${COMPOSE[*]}"
    "${COMPOSE[@]}" down -v
    echo "==> Stopped. Data volume removed."
    ;;
  *)
    echo "Usage: $0 [--volumes]" >&2
    exit 1
    ;;
esac
