FROM ros:jazzy-ros-base

RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
    build-essential cmake git gdb ninja-build sudo \
    clangd-18 clang-format-18 clang-tidy-18 \
    libeigen3-dev libmodbus-dev python3-yaml python3-venv \
    python3-colcon-common-extensions python3-rosdep \
    ros-jazzy-ros2-control ros-jazzy-ros2-controllers \
    ros-jazzy-control-toolbox ros-jazzy-rmw-cyclonedds-cpp \
    ros-jazzy-xacro ros-jazzy-robot-state-publisher \
    && rm -rf /var/lib/apt/lists/*

RUN python3 -m venv /opt/lint && /opt/lint/bin/pip install --no-cache-dir ruff==0.11.12 \
    && ln -s /opt/lint/bin/ruff /usr/local/bin/ruff
ENV RMW_IMPLEMENTATION=rmw_cyclonedds_cpp
RUN if id ubuntu >/dev/null 2>&1; then userdel -r ubuntu; fi \
    && useradd --create-home --uid 1000 --shell /bin/bash --groups dialout developer \
    && echo 'developer ALL=(ALL) NOPASSWD:ALL' > /etc/sudoers.d/developer \
    && chmod 0440 /etc/sudoers.d/developer \
    && echo 'source /opt/ros/jazzy/setup.bash' >> /home/developer/.bashrc \
    && echo 'if [[ -f install/local_setup.bash ]]; then source install/local_setup.bash; fi' >> /home/developer/.bashrc
USER developer
WORKDIR /home/developer
