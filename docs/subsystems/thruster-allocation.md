# Thruster allocation

For fixed directions the effectiveness model maps individual physical thrusts to body
wrench. A precomputed allocation matrix maps the requested wrench to individual thrusts.
They have opposite mapping directions and are not generally interchangeable inverses.
Geometry generation and explicit input are both supported. Tagging, ordering and precedence
remain open.

Use hardware-supplied constraints. Scale a realizable direction proportionally on
saturation. Report saturation to motion control. The calculated allocation does not
establish actual thrust. Temporary derating changes admissible limits while nominal
normalization stays fixed. Hardware owns the nonlinear drive mapping.

A confirmed failure ends normal operation and invokes safety policy. Automatic
redistribution is not required. Do not infer a physical safe state from this handoff.

## Requirement links

- [ALLOC-001 — Geometry](../system/system-requirements.md#alloc-001)
- [ALLOC-002 — Normalized output](../system/system-requirements.md#alloc-002)
- [ALLOC-003 — Normalization and matrices](../system/system-requirements.md#alloc-003)
- [ALLOC-004 — Saturation and failure](../system/system-requirements.md#alloc-004)
