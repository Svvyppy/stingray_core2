# Robot configuration

Logical profile data covers structure, mass properties, hydrostatics, hydrodynamics,
devices, controller settings, safety policies and deployment. Required fields depend
on the selected functions. Current geometry.yaml, sensors.yaml, thrusters.yaml and
controllers.yaml are implementation inputs, not an approved universal schema.

Support describes what a configuration can provide. Availability reflects current
dependencies. Active describes engagement. A missing position estimate can make
positioning unavailable without changing configured support. Loss during use needs
an approved response. Count and arrangement of thrusters alone do not certify modes.

## Requirement links

- [ARC-001 — Control authority](../system/system-requirements.md#arc-001)
- [ARC-002 — Profile extensibility](../system/system-requirements.md#arc-002)
- [ARC-003 — Physical data](../system/system-requirements.md#arc-003)
- [ARC-004 — Capability status](../system/system-requirements.md#arc-004)
