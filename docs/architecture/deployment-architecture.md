# Deployment architecture

One vehicle runs one Core on one onboard computer in a dedicated ROS domain.
Remote Stingray, operator and localization clients integrate through public ROS interfaces.
An MCU executes separate firmware. Neither it nor a remote client hosts a Core component.

Within one Controller Manager update, motion control produces the allocation input before
allocation produces actuator commands. The hardware-facing read and write phases surround
controller execution. Controller chaining is a candidate, pending detailed design.
Estimation may run independently or locally on this host. Process composition follows
timing and isolation analysis. Keep placement in deployment configuration.

## Migration from v1.0.0

Review plans assuming a second Core host. Move Core components to the onboard host,
identify genuinely external clients and check latency, clock assumptions, QoS, loss
and reconnect behavior at each network boundary. Re-evaluate the combined host budget.
See [ADR-0001](../adr/0001-core-host.md).

## Requirement links

- [ARC-008 — Control placement](../system/system-requirements.md#arc-008)
- [ARC-009 — Host boundary](../system/system-requirements.md#arc-009)
- [ARC-010 — Governance alignment](../system/system-requirements.md#arc-010)
