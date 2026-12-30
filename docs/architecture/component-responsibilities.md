# Component responsibilities

| Responsibility | Owns | Handoff |
|---|---|---|
| [Sensor integration](../subsystems/sensor-integration.md) | Units, measurement provenance, calibration boundaries | Qualified measurements |
| [Estimation](../subsystems/state-estimation.md) | State, reference, validity and uncertainty | State consumers |
| [Motion control](../subsystems/motion-control.md) | Regulation and compensation | Body wrench |
| [Allocation](../subsystems/thruster-allocation.md) | Geometry, constraints and saturation | Normalized thrust |
| [Auxiliary control](../subsystems/auxiliary-actuators.md) | Functional operations | Device requests |
| [Hardware](../subsystems/hardware-abstraction.md) | Physical limits and device mappings | Contracted exchange |
| [Safety](../subsystems/safety-management.md) | Authorization and system response | Component policies |
| [Diagnostics](../subsystems/diagnostics.md) | Aggregation and recording | Operator and engineering evidence |

The package names in the earlier developer guide are candidates. A functional boundary
does not require a separate package, process or node.
