# Safety concept

The safety coordinator manages permissions and cross-component policy. Local components
own detection and assigned responses. Diagnostic aggregation is not a prerequisite for
safety decisions. Operators and authorized external applications can request activation
according to profile policy. A request alone does not grant authorization.

Actuator protection must remain effective without ROS, Linux, networking or clients.
Allocate watchdogs, limits and safe-state transitions to embedded protection as required
by hazard analysis. Independently verify the boundary with upstream dependencies absent.

No vehicle-specific response, physical threshold or authorization for operation is
established here. See [policy requirements](safety-requirements.md) and
[open hazards](hazard-log.md).

## Requirement links

- [SAFE-002 — Layered responsibility](../system/system-requirements.md#safe-002)
