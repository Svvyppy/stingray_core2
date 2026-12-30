FROM ros:jazzy-ros-base

RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
    build-essential cmake git openssh-client gdb ninja-build sudo \
    clang-20 clangd-20 clang-format-20 clang-tidy-20 \
    libeigen3-dev libmodbus-dev python3-yaml python3-venv \
    python3-colcon-common-extensions python3-rosdep \
    ros-jazzy-ros2-control ros-jazzy-ros2-controllers \
    ros-jazzy-control-toolbox ros-jazzy-rmw-cyclonedds-cpp \
    ros-jazzy-rqt ros-jazzy-rqt-common-plugins ros-jazzy-rviz2 \
    ros-jazzy-joy ros-jazzy-tf2-tools libgl1-mesa-dri mesa-utils xauth \
    ros-jazzy-xacro ros-jazzy-robot-state-publisher \
    && rm -rf /var/lib/apt/lists/*

RUN for tool in clang clang++ clangd clang-format clang-tidy; do \
        ln -s "/usr/bin/$tool-20" "/usr/local/bin/$tool"; \
    done

RUN python3 -m venv /opt/lint && /opt/lint/bin/pip install --no-cache-dir ruff==0.11.12 \
    && ln -s /opt/lint/bin/ruff /usr/local/bin/ruff
ENV RMW_IMPLEMENTATION=rmw_cyclonedds_cpp
ARG DEV_UID=1000
ARG DEV_GID=1000
RUN if id ubuntu >/dev/null 2>&1; then userdel -r ubuntu; fi \
    && (getent group "$DEV_GID" >/dev/null || groupadd --gid "$DEV_GID" developer) \
    && useradd --no-log-init --create-home --uid "$DEV_UID" --gid "$DEV_GID" --shell /bin/bash --groups dialout developer \
    && echo 'developer ALL=(ALL) NOPASSWD:ALL' > /etc/sudoers.d/developer \
    && chmod 0440 /etc/sudoers.d/developer \
    && echo 'source /opt/ros/jazzy/setup.bash' >> /home/developer/.bashrc \
    && echo 'if [[ -f install/local_setup.bash ]]; then source install/local_setup.bash; fi' >> /home/developer/.bashrc
USER developer
WORKDIR /home/developer

COPY --from=ghcr.io/astral-sh/uv:0.14.0 /uv /uvx /usr/local/bin/
ENV PATH="/home/developer/.local/bin:${PATH}"
RUN uv tool install --no-cache specify-cli==1.5.1 \
    && specify --help > /dev/null

COPY --chmod=755 docker/codex /usr/local/bin/codex
