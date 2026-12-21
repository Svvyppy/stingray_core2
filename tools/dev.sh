#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
bash tools/prepare-display.sh
image=stingray-core2-dev:local
if [[ "${1:-}" == build ]] || ! docker image inspect "$image" >/dev/null 2>&1; then
    docker build --build-arg DEV_UID="$(id -u)" --build-arg DEV_GID="$(id -g)" \
        -f docker/Dockerfile -t "$image" .
    if [[ "${1:-}" == build ]]; then exit 0; fi
fi
if [[ $# == 0 ]]; then set -- bash; fi
opts=()
if [[ -S "${SSH_AUTH_SOCK:-}" ]]; then
    opts+=(-v "$SSH_AUTH_SOCK:/tmp/ssh-agent" -e SSH_AUTH_SOCK=/tmp/ssh-agent)
fi
if name=$(git config user.name); then
    opts+=(-e "GIT_AUTHOR_NAME=$name" -e "GIT_COMMITTER_NAME=$name")
fi
if email=$(git config user.email); then
    opts+=(-e "GIT_AUTHOR_EMAIL=$email" -e "GIT_COMMITTER_EMAIL=$email")
fi
exec docker compose run --rm --no-deps "${opts[@]}" \
    dev bash -ec 'if [[ -f install/local_setup.bash ]]; then source install/local_setup.bash; fi; exec "$@"' -- "$@"
