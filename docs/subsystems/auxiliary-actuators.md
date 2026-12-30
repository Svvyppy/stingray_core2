# Auxiliary actuators

A public operation expresses device function. A client might request light intensity
or gripper closure. These are examples pending selection of actual device classes.
Typed contracts distinguish configured instances. Default integration uses ros2_control.
A specialized component needs documented justification and unambiguous ownership.

For each device review startup, deactivation, stale requests, link loss, recovery and
repeat execution against its own safety policy. Motion authorization does not imply
authorization for all auxiliary groups.

## Requirement links

- [AUX-001 — Actuator abstraction](../system/system-requirements.md#aux-001)
- [AUX-002 — Device contracts](../system/system-requirements.md#aux-002)
