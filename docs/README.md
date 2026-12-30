# stingray_core2 engineering handbook

Start with the [ratified constitution](../.specify/memory/constitution.md) and
[system overview](system/system-overview.md). The [system baseline](system/system-requirements.md)
links each obligation to [discovery decisions](system/discovery-register.md) and
[planned checks](verification/requirements-traceability.md).

**Verified** means inspected implementation. **Approved** means reviewed direction.
**Proposed** labels examples or draft details. **Assumptions** need validation.
**NEEDS CLARIFICATION** marks unresolved decisions. The baseline describes intended
behavior except where an implementation observation is explicitly identified.

## System

- [System overview](system/system-overview.md)
- [System boundaries](system/system-boundaries.md)
- [System constraints and implementation gaps](system/system-constraints.md)
- [Terminology](system/terminology.md)
- [Open engineering decisions](system/open-questions.md)

## Architecture

- [System architecture](architecture/system-architecture.md)
- [Component responsibilities](architecture/component-responsibilities.md)
- [Deployment architecture](architecture/deployment-architecture.md)
- [Frames and physical conventions](architecture/coordinate-conventions.md)
- [Robot configuration](architecture/robot-configuration.md)
- [Timing and clocks](architecture/timing-architecture.md)

## Subsystems

- [Motion control](subsystems/motion-control.md)
- [Thruster allocation](subsystems/thruster-allocation.md)
- [Auxiliary actuators](subsystems/auxiliary-actuators.md)
- [State estimation](subsystems/state-estimation.md)
- [Sensor integration](subsystems/sensor-integration.md)
- [Hardware abstraction](subsystems/hardware-abstraction.md)
- [Safety management](subsystems/safety-management.md)
- [Diagnostics and recording](subsystems/diagnostics.md)

## Interfaces

- [Interface catalog](interfaces/README.md)
- [Public interfaces](interfaces/public-interfaces.md)
- [Internal interfaces](interfaces/internal-interfaces.md)
- [Interface control documents](interfaces/icd/README.md)

## Safety

- [Safety concept](safety/safety-concept.md)
- [Fault classification](safety/fault-classification.md)
- [Vehicle policy review](safety/safety-requirements.md)
- [System hazard log](safety/hazard-log.md)

## Verification

- [Verification strategy](verification/verification-strategy.md)
- [Simulation strategy](verification/simulation-strategy.md)

## Architecture decisions

Follow the existing [ADR procedure](adr/README.md).

- [ADR-0001 · Centralized Core and distributed clients](adr/0001-core-host.md)
- [ADR-0002 · Platform and command ownership](adr/0002-platform.md)
- [ADR-0003 · Motion modes and compensation](adr/0003-motion.md)
- [ADR-0004 · Body and navigation frames](adr/0004-frames.md)
- [ADR-0005 · Qualified navigation estimates](adr/0005-state.md)
- [ADR-0006 · Normalized thrust allocation](adr/0006-allocation.md)
- [ADR-0007 · Functional auxiliary devices](adr/0007-auxiliary.md)
- [ADR-0008 · Hardware and firmware contracts](adr/0008-hardware.md)
- [ADR-0009 · Layered safety and evidence](adr/0009-safety.md)
- [ADR-0010 · Clock domains and timing](adr/0010-time.md)
- [ADR-0011 · ROS integration boundaries](adr/0011-interfaces.md)
- [ADR-0012 · Health and recorded evidence](adr/0012-observability.md)
- [ADR-0013 · Simulation and verification boundaries](adr/0013-verification.md)

## Earlier material

[Original boundaries](architecture.md) and [developer notes](stingray_core2.md) remain
for historical context. Their velocity wording, candidate protocols, draft packages and
mock commands do not override the approved baseline. Review [known gaps](system/system-constraints.md).
