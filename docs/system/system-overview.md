# System overview

stingray_core2 is the onboard control platform for underwater vehicles and test rigs.
It executes externally selected motion and device requests. It estimates vehicle state,
stabilizes motion, allocates thrust and coordinates safety across software and hardware.

## Implementation snapshot · 2026-12-30

Verified by source inspection only. [stingray_description](../../src/stingray_description/)
provides Xacro, meshes, sensor placements, mock hardware and display launch.
[stingray_bringup](../../src/stingray_bringup/) selects a profile and controller parameters.
Its [launch file](../../src/stingray_bringup/launch/core.launch.py) enables mock control,
starts robot_state_publisher, ros2_control and controller spawners, with optional RViz.
The configured forward command controller accepts thruster commands directly for testing.

| Profile | Configured channels | Evidence boundary |
|---|---:|---|
| bench2 | 2 | Educational geometry, mock test fixture |
| demo | 10 | Educational geometry, mock test fixture |
| neowelt | 10 | CAD-derived positions, frame alignment still needs review |
| nulina | 6 | Incomplete poses, unsuitable as validated geometry |

Channel count is not proof of control authority. No implementation of the target motion
controller, allocator, estimator, MCU communication, operational safety manager or full
diagnostic stack was found in the two packages. The existing mock path cannot demonstrate
physical performance. No vehicle capability is certified by this review.

## Requirement links

- [SYS-001 — Reusable platform](../system/system-requirements.md#sys-001)
