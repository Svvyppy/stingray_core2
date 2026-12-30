# Timing and clocks

| Class | Consequence of lateness |
|---|---|
| Hard | A mandatory constraint is violated |
| Firm | Late result has no value, some misses may be tolerable |
| Soft | Late result retains reduced value |
| Non-real-time | No deadline guarantee required |

No class has yet been assigned to the main loop. Standard Linux and ROS 2 imply no
hard guarantee. A profile update rate is not a validated deadline.

## Timing contract review

Identify the execution path, class rationale, clock, period or trigger, measurement points,
deadline, jitter allowance, execution budget, maximum data age, communication timeout,
miss response and verification load as applicable. Record the source of each bound.

Public stamps use ROS Time. Duration measurements may use a monotonic clock.
Preserve device time provenance. Subtract timestamps only in comparable domains.
Test pauses, jumps, replay and delayed reception against the selected contract.

## Requirement links

- [TIM-001 — Execution paths](../system/system-requirements.md#tim-001)
- [TIM-002 — Timing contracts](../system/system-requirements.md#tim-002)
- [TIM-003 — Clock domains](../system/system-requirements.md#tim-003)
