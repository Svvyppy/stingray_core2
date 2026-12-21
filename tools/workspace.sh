#!/usr/bin/env bash
set -eo pipefail
cd "$(dirname "$0")/.."
source /opt/ros/jazzy/setup.bash

lint() {
    clang-format-18 --dump-config --style=file >/dev/null
    clang-tidy-18 --verify-config
    find src -type f \( -name '*.cpp' -o -name '*.hpp' -o -name '*.h' -o -name '*.c' -o -name '*.cc' \) \
        -exec clang-format-18 --dry-run --Werror {} +
    ruff check .
    ruff format --check .
    python3 - <<'PY'
import json
from pathlib import Path
import yaml
json.loads(Path(".devcontainer/devcontainer.json").read_text())
for path in Path(".github").rglob("*.yml"):
    yaml.safe_load(path.read_text())
PY
    ros2 pkg prefix controller_manager
    ros2 pkg prefix rmw_cyclonedds_cpp
}

case "${1:-check}" in
    lint) lint; exit 0 ;;
    check) lint ;;
    build) ;;
    *) echo "Usage: bash tools/workspace.sh [build|lint|check]" >&2; exit 2 ;;
esac

packages=$(colcon list --base-paths src --names-only)
if [[ -z "$packages" ]]; then
    echo "No packages in src. Skipping package build and tests."
    exit 0
fi
colcon build --base-paths src --symlink-install --cmake-args \
    -DCMAKE_BUILD_TYPE=RelWithDebInfo -DCMAKE_CXX_STANDARD=20 \
    -DCMAKE_CXX_STANDARD_REQUIRED=ON -DCMAKE_CXX_EXTENSIONS=OFF \
    -DCMAKE_EXPORT_COMPILE_COMMANDS=ON
if [[ "${1:-check}" == check ]]; then
    colcon test --base-paths src --return-code-on-test-failure || {
        colcon test-result --verbose
        exit 1
    }
    colcon test-result --verbose
fi
