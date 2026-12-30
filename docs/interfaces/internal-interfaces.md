# Internal interfaces

| Producer → consumer | Payload | Meaning |
|---|---|---|
| Motion → allocation | Fx, Fy, Fz in N and Mx, My, Mz in N·m | FRD, fixed body origin |
| Allocation → motion | Saturation flag | Sole allocation feedback to motion control |
| Allocation → hardware | Per-channel normalized physical thrust | Nominal scale, distinct from motor drive signal |
| Hardware → allocation | Physical constraints and availability | Includes applicable dynamic limits |
| Estimation → motion | Qualified state | Preserve references, validity and time |
| Health sources → diagnostics and safety | Condition and context | Independent consumption |

Normalized vehicle-axis commands and normalized individual thrust requests occupy
different boundaries. Current mock thrust fields do not define either numeric range.
See [allocation](../subsystems/thruster-allocation.md) and [time](../architecture/timing-architecture.md).
