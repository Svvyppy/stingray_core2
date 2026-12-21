#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
bash tools/prepare-display.sh
if [[ "${1:-}" == build ]]; then
    exec docker compose build dev
fi
if [[ $# == 0 ]]; then set -- bash; fi
exec docker compose run --rm --no-deps --user "$(id -u):$(id -g)" -e HOME=/tmp \
    dev bash -ec 'if [[ -f install/local_setup.bash ]]; then source install/local_setup.bash; fi; exec "$@"' -- "$@"
