# Motion control

| Mode | Surge and sway | Vertical | Attitude |
|---|---|---|---|
| Open-loop | Normalized | Normalized | Normalized |
| Stabilized | Normalized open-loop | Depth or altitude | Roll, pitch, yaw |
| Dynamic positioning | Target position | Target vertical coordinate | Target attitude |
| Mixed | Allowed combinations of explicitly selected axis semantics | Profile-dependent | Profile-dependent |

A normalized input does not promise a physical speed. Complete open-loop mode excludes
dynamic and hydrostatic compensation. Elsewhere the profile and mode select compensation.
Only motion control computes it. The client shapes transitions and resolves relative moves.
The output is a wrench at the [body origin](../architecture/coordinate-conventions.md).
Secondary vertical constraints require an approved policy. No algorithm is selected here.

## Requirement links

- [MOT-001 — Mode semantics](../system/system-requirements.md#mot-001)
- [MOT-002 — Open-loop axes](../system/system-requirements.md#mot-002)
- [MOT-003 — Setpoint ownership](../system/system-requirements.md#mot-003)
- [MOT-004 — Control output](../system/system-requirements.md#mot-004)
