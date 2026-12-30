# Hardware abstraction

The ros2_control interface exposes commands and state. A device adapter applies physical
semantics, a codec handles message representation and a transport exchanges bytes.
These are responsibilities that may share a library. Partition components by connection,
shared resources, lifecycle, timing and fault isolation.

A profile identifies device role independently of address. Compare expected type,
available identity, capabilities and contract revision. Track firmware revision separately.
Model system-required, capability-required and optional devices. Reconnect automatically,
then recheck readiness. Restoring telemetry does not reauthorize actuators.

See [ICD guidance](../interfaces/icd/README.md) and [safety requirements](../safety/safety-requirements.md).

## Requirement links

- [HW-001 — Topology](../system/system-requirements.md#hw-001)
- [HW-002 — Exchange timing](../system/system-requirements.md#hw-002)
- [HW-003 — Readiness dependencies](../system/system-requirements.md#hw-003)
- [HW-004 — Identity](../system/system-requirements.md#hw-004)
