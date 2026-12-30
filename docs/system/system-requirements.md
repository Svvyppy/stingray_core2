# System requirements

Approved discovery baseline under [Constitution v2.0.0](../../.specify/memory/constitution.md).
Each entry consolidates source decisions into a system obligation or scope boundary.
Check links describe planned acceptance observations. Resolve [open items](open-questions.md)
before specifying dependent behavior. Approval does not assert implementation or a passing test.

## SYS-001

**Reusable platform.** Core shall serve AUVs, ROVs, hybrids and benches through a common public API usable independently of Stingray.

Sources [SD-001](discovery-register.md#sd-001), [SD-002](discovery-register.md#sd-002), [SD-003](discovery-register.md#sd-003), [SD-004](discovery-register.md#sd-004).

[Context](../system/system-overview.md) · [CHECK-001](../verification/requirements-traceability.md#check-001)

## SYS-002

**Command ownership.** External applications shall arbitrate command sources. Core shall execute supported modes and enforce validity and safety independently of client identity.

Sources [SD-005](discovery-register.md#sd-005), [SD-006](discovery-register.md#sd-006).

[Context](../system/system-boundaries.md) · [CHECK-002](../verification/requirements-traceability.md#check-002)

## ICD-001

**Firmware boundary.** Core and independently developed firmware shall implement shared behavioral contracts.

Sources [SD-007](discovery-register.md#sd-007), [SD-008](discovery-register.md#sd-008).

[Context](../interfaces/icd/README.md) · [CHECK-003](../verification/requirements-traceability.md#check-003)

## MOT-001

**Mode semantics.** Core shall support open-loop, stabilized, positioning and permitted mixed commands, including depth and altitude regulation with applicable secondary constraints. Clients shall supply target points for positioning.

Sources [SD-009](discovery-register.md#sd-009), [SD-010](discovery-register.md#sd-010), [SD-011](discovery-register.md#sd-011), [SD-012](discovery-register.md#sd-012), [SD-013](discovery-register.md#sd-013), [SD-014](discovery-register.md#sd-014).

[Context](../subsystems/motion-control.md) · [CHECK-004](../verification/requirements-traceability.md#check-004)

## SYS-003

**Public motion boundary.** The public API shall expose operational modes only and exclude direct wrench and individual thruster requests.

Sources [SD-015](discovery-register.md#sd-015), [SD-016](discovery-register.md#sd-016).

[Context](../interfaces/public-interfaces.md) · [CHECK-005](../verification/requirements-traceability.md#check-005)

## ARC-001

**Control authority.** Profiles shall declare controllable degrees of freedom and support partial actuation.

Sources [SD-017](discovery-register.md#sd-017), [SD-018](discovery-register.md#sd-018).

[Context](../architecture/robot-configuration.md) · [CHECK-006](../verification/requirements-traceability.md#check-006)

## AUX-001

**Actuator abstraction.** Core shall separate functional controllers from concrete actuator hardware.

Sources [SD-019](discovery-register.md#sd-019), [SD-020](discovery-register.md#sd-020).

[Context](../subsystems/auxiliary-actuators.md) · [CHECK-007](../verification/requirements-traceability.md#check-007)

## ARC-002

**Profile extensibility.** Supported combinations shall require configuration only. New devices and algorithms shall be independently extensible.

Sources [SD-021](discovery-register.md#sd-021), [SD-022](discovery-register.md#sd-022).

[Context](../architecture/robot-configuration.md) · [CHECK-008](../verification/requirements-traceability.md#check-008)

## ARC-003

**Physical data.** Required physical fields shall follow the enabled model and algorithm dependencies.

Sources [SD-023](discovery-register.md#sd-023), [SD-024](discovery-register.md#sd-024).

[Context](../architecture/robot-configuration.md) · [CHECK-009](../verification/requirements-traceability.md#check-009)

## ARC-004

**Capability status.** Core shall distinguish configured support, runtime availability and active use at startup and during operation.

Sources [SD-025](discovery-register.md#sd-025), [SD-026](discovery-register.md#sd-026).

[Context](../architecture/robot-configuration.md) · [CHECK-010](../verification/requirements-traceability.md#check-010)

## MOT-002

**Open-loop axes.** Fully open-loop control shall use normalized demands without velocity regulation or compensation. Stabilized surge and sway shall also be normalized and open-loop.

Sources [SD-027](discovery-register.md#sd-027), [SD-028](discovery-register.md#sd-028).

[Context](../subsystems/motion-control.md) · [CHECK-011](../verification/requirements-traceability.md#check-011)

## EST-001

**Velocity references.** Core shall distinguish ground-relative and water-relative velocity.

Sources [SD-029](discovery-register.md#sd-029), [SD-030](discovery-register.md#sd-030).

[Context](../subsystems/state-estimation.md) · [CHECK-012](../verification/requirements-traceability.md#check-012)

## MOT-003

**Setpoint ownership.** The client shall shape setpoint transitions. Stabilized horizontal commands shall remain normalized.

Sources [SD-031](discovery-register.md#sd-031), [SD-032](discovery-register.md#sd-032).

[Context](../subsystems/motion-control.md) · [CHECK-013](../verification/requirements-traceability.md#check-013)

## EST-002

**Velocity use.** Velocity estimates shall be available for telemetry and internal algorithms without a separate public velocity regulator.

Sources [SD-033](discovery-register.md#sd-033), [SD-034](discovery-register.md#sd-034).

[Context](../subsystems/state-estimation.md) · [CHECK-014](../verification/requirements-traceability.md#check-014)

## MOT-004

**Control output.** Motion control shall select compensation by profile and mode, validate mixed requests and produce a physical wrench.

Sources [SD-035](discovery-register.md#sd-035), [SD-036](discovery-register.md#sd-036), [SD-037](discovery-register.md#sd-037), [SD-038](discovery-register.md#sd-038).

[Context](../subsystems/motion-control.md) · [CHECK-015](../verification/requirements-traceability.md#check-015)

## ARC-005

**Frames and origin.** Core shall use FRD and geographically referenced NED with explicit ROS conversions and a fixed structural body origin.

Sources [SD-039](discovery-register.md#sd-039), [SD-040](discovery-register.md#sd-040), [SD-041](discovery-register.md#sd-041), [SD-042](discovery-register.md#sd-042), [SD-043](discovery-register.md#sd-043).

[Context](../architecture/coordinate-conventions.md) · [CHECK-016](../verification/requirements-traceability.md#check-016)

## ARC-006

**Vertical and attitude conventions.** Depth shall increase down and altitude up. Individual angles shall use RPY and full estimates and tf2 shall use quaternions.

Sources [SD-044](discovery-register.md#sd-044), [SD-045](discovery-register.md#sd-045), [SD-046](discovery-register.md#sd-046), [SD-047](discovery-register.md#sd-047), [SD-048](discovery-register.md#sd-048).

[Context](../architecture/coordinate-conventions.md) · [CHECK-017](../verification/requirements-traceability.md#check-017)

## ARC-007

**Reference semantics.** Rotations shall follow the right-hand rule. Core shall identify heading reference, support local and external origins and express wrench about the structural origin.

Sources [SD-049](discovery-register.md#sd-049), [SD-050](discovery-register.md#sd-050), [SD-051](discovery-register.md#sd-051), [SD-052](discovery-register.md#sd-052).

[Context](../architecture/coordinate-conventions.md) · [CHECK-018](../verification/requirements-traceability.md#check-018)

## SYS-004

**Units.** Physical Core interfaces shall use SI with conversions at hardware boundaries.

Sources [SD-053](discovery-register.md#sd-053), [SD-054](discovery-register.md#sd-054).

[Context](../architecture/coordinate-conventions.md) · [CHECK-019](../verification/requirements-traceability.md#check-019)

## EST-003

**Modular estimator.** Estimation shall accept device estimates and fusion, permit algorithm replacement and represent variable availability explicitly.

Sources [SD-055](discovery-register.md#sd-055), [SD-056](discovery-register.md#sd-056), [SD-057](discovery-register.md#sd-057), [SD-058](discovery-register.md#sd-058), [SD-059](discovery-register.md#sd-059), [SD-060](discovery-register.md#sd-060).

[Context](../subsystems/state-estimation.md) · [CHECK-020](../verification/requirements-traceability.md#check-020)

## EST-004

**Input strategies.** Core shall accept external navigation estimates and support single, redundant and fused strategies by configuration.

Sources [SD-061](discovery-register.md#sd-061), [SD-062](discovery-register.md#sd-062), [SD-063](discovery-register.md#sd-063), [SD-064](discovery-register.md#sd-064).

[Context](../subsystems/state-estimation.md) · [CHECK-021](../verification/requirements-traceability.md#check-021)

## SENS-001

**Measurement processing.** Initial integration shall support IMU/AHRS, depth, pressure, DVL and altimeter classes, accepting primary and derived values according to device contracts.

Sources [SD-065](discovery-register.md#sd-065), [SD-066](discovery-register.md#sd-066), [SD-067](discovery-register.md#sd-067).

[Context](../subsystems/sensor-integration.md) · [CHECK-022](../verification/requirements-traceability.md#check-022)

## SENS-002

**Time provenance.** Core shall prefer acquisition time, retain reception time and expose timing quality.

Sources [SD-068](discovery-register.md#sd-068), [SD-069](discovery-register.md#sd-069).

[Context](../subsystems/sensor-integration.md) · [CHECK-023](../verification/requirements-traceability.md#check-023)

## SENS-003

**Calibration and quality.** Core shall separate calibration responsibilities, store extrinsics in profiles, support operational calibration and expose validity and available quantitative quality.

Sources [SD-070](discovery-register.md#sd-070), [SD-071](discovery-register.md#sd-071), [SD-072](discovery-register.md#sd-072), [SD-073](discovery-register.md#sd-073).

[Context](../subsystems/sensor-integration.md) · [CHECK-024](../verification/requirements-traceability.md#check-024)

## ALLOC-001

**Geometry.** Allocation shall support fixed-direction thrusters with generated or explicit matrices.

Sources [SD-074](discovery-register.md#sd-074), [SD-075](discovery-register.md#sd-075), [SD-076](discovery-register.md#sd-076).

[Context](../subsystems/thruster-allocation.md) · [CHECK-025](../verification/requirements-traceability.md#check-025)

## ALLOC-002

**Normalized output.** Allocation shall issue normalized physical thrust using physical constraints supplied by hardware, including applicable dynamic constraints.

Sources [SD-077](discovery-register.md#sd-077), [SD-078](discovery-register.md#sd-078), [SD-079](discovery-register.md#sd-079), [SD-080](discovery-register.md#sd-080).

[Context](../subsystems/thruster-allocation.md) · [CHECK-026](../verification/requirements-traceability.md#check-026)

## ALLOC-003

**Normalization and matrices.** Nominal scale shall remain fixed during derating. Both explicit effectiveness and precomputed allocation matrices shall be supported.

Sources [SD-081](discovery-register.md#sd-081), [SD-082](discovery-register.md#sd-082), [SD-083](discovery-register.md#sd-083), [SD-084](discovery-register.md#sd-084).

[Context](../subsystems/thruster-allocation.md) · [CHECK-027](../verification/requirements-traceability.md#check-027)

## ALLOC-004

**Saturation and failure.** Allocation shall scale feasible directions proportionally on saturation and return a saturation flag only to motion control. Confirmed thruster failure shall end normal control and invoke safety management.

Sources [SD-085](discovery-register.md#sd-085), [SD-086](discovery-register.md#sd-086), [SD-087](discovery-register.md#sd-087), [SD-088](discovery-register.md#sd-088).

[Context](../subsystems/thruster-allocation.md) · [CHECK-028](../verification/requirements-traceability.md#check-028)

## AUX-002

**Device contracts.** Core shall provide typed functional operations for named discrete and continuous devices, using ros2_control unless a specialized component is justified. Each device shall have a safety policy.

Sources [SD-089](discovery-register.md#sd-089), [SD-090](discovery-register.md#sd-090), [SD-091](discovery-register.md#sd-091), [SD-092](discovery-register.md#sd-092), [SD-093](discovery-register.md#sd-093), [SD-094](discovery-register.md#sd-094), [SD-095](discovery-register.md#sd-095), [SD-096](discovery-register.md#sd-096).

[Context](../subsystems/auxiliary-actuators.md) · [CHECK-029](../verification/requirements-traceability.md#check-029)

## HW-001

**Topology.** Hardware integration shall support direct devices and single or multiple MCUs with distinct interface, adapter, codec and transport responsibilities.

Sources [SD-097](discovery-register.md#sd-097), [SD-098](discovery-register.md#sd-098), [SD-099](discovery-register.md#sd-099), [SD-100](discovery-register.md#sd-100).

[Context](../subsystems/hardware-abstraction.md) · [CHECK-030](../verification/requirements-traceability.md#check-030)

## HW-002

**Exchange timing.** Synchronous or asynchronous exchanges shall meet device timing contracts and isolate potentially blocking work.

Sources [SD-101](discovery-register.md#sd-101), [SD-102](discovery-register.md#sd-102).

[Context](../subsystems/hardware-abstraction.md) · [CHECK-031](../verification/requirements-traceability.md#check-031)

## ICD-002

**Contract coverage.** Each versioned ICD shall cover representation, behavior, timing, safety, compatibility and verification.

Sources [SD-103](discovery-register.md#sd-103), [SD-104](discovery-register.md#sd-104).

[Context](../interfaces/icd/README.md) · [CHECK-032](../verification/requirements-traceability.md#check-032)

## HW-003

**Readiness dependencies.** Device readiness shall reflect system, capability and optional dependencies.

Sources [SD-105](discovery-register.md#sd-105), [SD-106](discovery-register.md#sd-106).

[Context](../subsystems/hardware-abstraction.md) · [CHECK-033](../verification/requirements-traceability.md#check-033)

## SAFE-001

**Authorization and reconnection.** Core shall authorize groups independently, require explicit thruster authorization and restore communications automatically without resuming actuator operation until rechecked and reactivated.

Sources [SD-107](discovery-register.md#sd-107), [SD-108](discovery-register.md#sd-108), [SD-109](discovery-register.md#sd-109), [SD-110](discovery-register.md#sd-110).

[Context](../safety/safety-requirements.md) · [CHECK-034](../verification/requirements-traceability.md#check-034)

## HW-004

**Identity.** Core shall check available identity, expected capabilities and contract compatibility independently of firmware release and physical address.

Sources [SD-111](discovery-register.md#sd-111), [SD-112](discovery-register.md#sd-112), [SD-113](discovery-register.md#sd-113), [SD-114](discovery-register.md#sd-114).

[Context](../subsystems/hardware-abstraction.md) · [CHECK-035](../verification/requirements-traceability.md#check-035)

## SAFE-002

**Layered responsibility.** Components shall own local checks and system safety shall coordinate policy. Operators and authorized external applications may request activation under that policy.

Sources [SD-115](discovery-register.md#sd-115), [SD-116](discovery-register.md#sd-116), [SD-117](discovery-register.md#sd-117), [SD-118](discovery-register.md#sd-118).

[Context](../safety/safety-concept.md) · [CHECK-036](../verification/requirements-traceability.md#check-036)

## SAFE-003

**Safety requests.** Safety operations shall distinguish activation, deactivation, acknowledgement, recovery and emergency intervention from motion commands. Independent protection shall follow hazard analysis.

Sources [SD-119](discovery-register.md#sd-119), [SD-120](discovery-register.md#sd-120), [SD-121](discovery-register.md#sd-121), [SD-122](discovery-register.md#sd-122).

[Context](../safety/safety-requirements.md) · [CHECK-037](../verification/requirements-traceability.md#check-037)

## SAFE-004

**Impact classification.** Vehicle policies shall apply a shared extensible fault taxonomy while evaluating severity separately from context-dependent safety impact.

Sources [SD-123](discovery-register.md#sd-123), [SD-124](discovery-register.md#sd-124), [SD-125](discovery-register.md#sd-125), [SD-126](discovery-register.md#sd-126), [SD-127](discovery-register.md#sd-127), [SD-128](discovery-register.md#sd-128).

[Context](../safety/fault-classification.md) · [CHECK-038](../verification/requirements-traceability.md#check-038)

## SAFE-005

**Fault lifecycle.** Core shall distinguish detection, confirmation, clearance, acknowledgement and recovery and propagate functional impact hierarchically.

Sources [SD-129](discovery-register.md#sd-129), [SD-130](discovery-register.md#sd-130), [SD-131](discovery-register.md#sd-131).

[Context](../safety/fault-classification.md) · [CHECK-039](../verification/requirements-traceability.md#check-039)

## SAFE-006

**Hazard traceability.** The hazard log shall connect hazards to safety requirements, owners, feature specifications and verification evidence.

Sources [SD-132](discovery-register.md#sd-132), [SD-133](discovery-register.md#sd-133).

[Context](../safety/hazard-log.md) · [CHECK-040](../verification/requirements-traceability.md#check-040)

## SAFE-007

**System state.** Core shall track lifecycle, safety, authorization, health and capabilities separately and restrict degraded operation to explicitly approved profile modes.

Sources [SD-134](discovery-register.md#sd-134), [SD-135](discovery-register.md#sd-135), [SD-136](discovery-register.md#sd-136), [SD-137](discovery-register.md#sd-137).

[Context](../subsystems/safety-management.md) · [CHECK-041](../verification/requirements-traceability.md#check-041)

## SAFE-008

**Recovery policies.** Profiles shall support context-dependent safe states, recovery by fault class and separate permission to operate.

Sources [SD-138](discovery-register.md#sd-138), [SD-139](discovery-register.md#sd-139), [SD-140](discovery-register.md#sd-140), [SD-141](discovery-register.md#sd-141).

[Context](../safety/safety-requirements.md) · [CHECK-042](../verification/requirements-traceability.md#check-042)

## SAFE-009

**Activation checks.** Activation checks shall combine platform, vehicle, subsystem and capability conditions.

Sources [SD-142](discovery-register.md#sd-142), [SD-143](discovery-register.md#sd-143).

[Context](../safety/safety-requirements.md) · [CHECK-043](../verification/requirements-traceability.md#check-043)

## VER-001

**Safety verification.** Verification shall assign methods and evidence per requirement and include independent component checks and reusable system fault scenarios.

Sources [SD-144](discovery-register.md#sd-144), [SD-145](discovery-register.md#sd-145), [SD-146](discovery-register.md#sd-146), [SD-147](discovery-register.md#sd-147).

[Context](../verification/verification-strategy.md) · [CHECK-044](../verification/requirements-traceability.md#check-044)

## VER-002

**Readiness and evidence.** Core, firmware and emulator shall share ICD conformance expectations. Evidence shall distinguish feature completion, integration, hardware test and operational readiness.

Sources [SD-148](discovery-register.md#sd-148), [SD-149](discovery-register.md#sd-149), [SD-150](discovery-register.md#sd-150), [SD-151](discovery-register.md#sd-151).

[Context](../verification/verification-strategy.md) · [CHECK-045](../verification/requirements-traceability.md#check-045)

## ARC-008

**Control placement.** Motion and allocation shall share a Controller Manager and update cycle. Estimator placement and process boundaries shall account for timing and isolation.

Sources [SD-152](discovery-register.md#sd-152), [SD-153](discovery-register.md#sd-153), [SD-154](discovery-register.md#sd-154), [SD-155](discovery-register.md#sd-155), [SD-156](discovery-register.md#sd-156).

[Context](../architecture/deployment-architecture.md) · [CHECK-046](../verification/requirements-traceability.md#check-046)

## ARC-009

**Host boundary.** All Core runtime components shall run on one standard Linux computer without mandatory PREEMPT_RT. Clients may run remotely.

Sources [SD-157](discovery-register.md#sd-157), [SD-158](discovery-register.md#sd-158), [SD-159](discovery-register.md#sd-159), [SD-160](discovery-register.md#sd-160).

[Context](../architecture/deployment-architecture.md) · [CHECK-047](../verification/requirements-traceability.md#check-047)

## TIM-001

**Execution paths.** Classify each timing path. Motion and allocation shall run at the same rate. Other paths may use independent rates or events.

Sources [SD-161](discovery-register.md#sd-161), [SD-162](discovery-register.md#sd-162), [SD-163](discovery-register.md#sd-163).

[Context](../architecture/timing-architecture.md) · [CHECK-048](../verification/requirements-traceability.md#check-048)

## TIM-002

**Timing contracts.** Each applicable path shall identify its clock and justified timing limits, with configuration constrained by those limits.

Sources [SD-164](discovery-register.md#sd-164), [SD-165](discovery-register.md#sd-165), [SD-166](discovery-register.md#sd-166).

[Context](../architecture/timing-architecture.md) · [CHECK-049](../verification/requirements-traceability.md#check-049)

## ARC-010

**Governance alignment.** The deployment baseline shall reflect centralized Core and distributed clients under Constitution VIII.

Sources [SD-167](discovery-register.md#sd-167), [SD-168](discovery-register.md#sd-168).

[Context](../architecture/deployment-architecture.md) · [CHECK-050](../verification/requirements-traceability.md#check-050)

## TIM-003

**Clock domains.** Public time shall use ROS Time. Physical duration checks may use monotonic clocks.

Sources [SD-169](discovery-register.md#sd-169), [SD-170](discovery-register.md#sd-170).

[Context](../architecture/timing-architecture.md) · [CHECK-051](../verification/requirements-traceability.md#check-051)

## ARC-011

**ROS graph.** Classify interfaces as public or internal, use a separate ROS domain per vehicle and start with standard ROS 2 QoS defaults.

Sources [SD-171](discovery-register.md#sd-171), [SD-172](discovery-register.md#sd-172), [SD-173](discovery-register.md#sd-173).

[Context](../interfaces/README.md) · [CHECK-052](../verification/requirements-traceability.md#check-052)

## DIAG-001

**Aggregation.** Components shall produce local diagnostics for central aggregation using standard ROS mechanisms and justified extensions.

Sources [SD-174](discovery-register.md#sd-174), [SD-175](discovery-register.md#sd-175), [SD-176](discovery-register.md#sd-176), [SD-177](discovery-register.md#sd-177).

[Context](../subsystems/diagnostics.md) · [CHECK-053](../verification/requirements-traceability.md#check-053)

## DIAG-002

**Safety separation.** Diagnostics and safety shall consume shared health sources independently. Category applicability shall follow vehicle configuration.

Sources [SD-178](discovery-register.md#sd-178), [SD-179](discovery-register.md#sd-179), [SD-180](discovery-register.md#sd-180), [SD-181](discovery-register.md#sd-181).

[Context](../subsystems/diagnostics.md) · [CHECK-054](../verification/requirements-traceability.md#check-054)

## DIAG-003

**Event identity.** Fault events shall provide stable identifiers, source, description and available context.

Sources [SD-182](discovery-register.md#sd-182), [SD-183](discovery-register.md#sd-183).

[Context](../subsystems/diagnostics.md) · [CHECK-055](../verification/requirements-traceability.md#check-055)

## DIAG-004

**Program logs.** Use standard ROS 2 logging with configurable rate and detail and bounded critical-path work.

Sources [SD-184](discovery-register.md#sd-184), [SD-185](discovery-register.md#sd-185), [SD-186](discovery-register.md#sd-186).

[Context](../subsystems/diagnostics.md) · [CHECK-056](../verification/requirements-traceability.md#check-056)

## DIAG-005

**Recording.** Core shall support rosbag2 recording profiles, distinct event records, revision metadata, replay, configurable storage management and performance metrics.

Sources [SD-187](discovery-register.md#sd-187), [SD-188](discovery-register.md#sd-188), [SD-189](discovery-register.md#sd-189), [SD-190](discovery-register.md#sd-190), [SD-191](discovery-register.md#sd-191), [SD-192](discovery-register.md#sd-192), [SD-193](discovery-register.md#sd-193).

[Context](../subsystems/diagnostics.md) · [CHECK-057](../verification/requirements-traceability.md#check-057)

## VER-003

**Test levels.** Support configuration mocks, SIL, HIL, ICD emulators and isolated control tests.

Sources [SD-194](discovery-register.md#sd-194), [SD-195](discovery-register.md#sd-195), [SD-196](discovery-register.md#sd-196), [SD-197](discovery-register.md#sd-197), [SD-198](discovery-register.md#sd-198), [SD-199](discovery-register.md#sd-199).

[Context](../verification/simulation-strategy.md) · [CHECK-058](../verification/requirements-traceability.md#check-058)

## VER-004

**Simulation parity.** Real and simulated components shall share functional contracts and be selectable by configuration. Scenarios shall be reproducible and results labeled by environment.

Sources [SD-200](discovery-register.md#sd-200), [SD-201](discovery-register.md#sd-201), [SD-202](discovery-register.md#sd-202), [SD-203](discovery-register.md#sd-203).

[Context](../verification/simulation-strategy.md) · [CHECK-059](../verification/requirements-traceability.md#check-059)

## VER-005

**Simulator boundary.** Core shall integrate with external simulators, support reuse of vehicle data and run without simulator dependencies. Record simulator selection separately.

Sources [SD-204](discovery-register.md#sd-204), [SD-205](discovery-register.md#sd-205), [SD-206](discovery-register.md#sd-206), [SD-207](discovery-register.md#sd-207), [SD-208](discovery-register.md#sd-208).

[Context](../verification/simulation-strategy.md) · [CHECK-060](../verification/requirements-traceability.md#check-060)

## VER-006

**Test coverage.** Functional requirements shall have stable IDs and acceptance criteria. Separate unit, integration and system automation and provide hardware-free configuration checks and contract tests.

Sources [SD-209](discovery-register.md#sd-209), [SD-210](discovery-register.md#sd-210), [SD-211](discovery-register.md#sd-211), [SD-212](discovery-register.md#sd-212).

[Context](../verification/verification-strategy.md) · [CHECK-061](../verification/requirements-traceability.md#check-061)

## VER-007

**Regression and CI.** Verify fixes for regressions where applicable, run hardware-independent checks in CI and link results and limitations to requirements.

Sources [SD-213](discovery-register.md#sd-213), [SD-214](discovery-register.md#sd-214), [SD-215](discovery-register.md#sd-215), [SD-216](discovery-register.md#sd-216).

[Context](../verification/verification-strategy.md) · [CHECK-062](../verification/requirements-traceability.md#check-062)
