#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
umask 077
if [[ ! -e .env ]]; then
    for group in input render; do
        if entry=$(getent group "$group"); then
            echo "${group^^}_GID=$(cut -d: -f3 <<< "$entry")"
        fi
    done > .env
fi
dir="$HOME/.cache/stingray-core2/x11"
mkdir -p "$dir"
if [[ -z "${DISPLAY:-}" ]]; then
    echo "No DISPLAY. Starting without GUI."
    exit 0
fi
command -v xauth >/dev/null || { echo "Install xauth on the host." >&2; exit 1; }
tmp=$(mktemp "$dir/.authority.XXXXXX")
trap 'rm -f "$tmp"' EXIT
xauth nlist "$DISPLAY" | sed 's/^..../ffff/' | xauth -f "$tmp" nmerge -
if [[ ! -s "$tmp" ]]; then
    echo "No X11 cookie for $DISPLAY. Check XAUTHORITY on the host." >&2
    exit 1
fi
mv -f "$tmp" "$dir/authority"
