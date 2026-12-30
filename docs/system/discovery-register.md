# Discovery register

Reviewed on 2026-12-30. These English summaries preserve original decision IDs.
SD-001 through SD-173 reflect explicit selections. SD-174 through SD-216 use the
approved recommendation path. The current [requirements](system-requirements.md)
consolidate overlapping decisions. SD-027 and SD-032 clarify normalized inputs,
SD-159 and SD-167 settle placement, and SD-169 and SD-170 qualify SD-164.

## SD-001

Support AUVs, ROVs, hybrids and test platforms.

[SYS-001](system-requirements.md#sys-001) · [ADR-0002](../adr/0002-platform.md)

## SD-002

Provide a reusable public API.

[SYS-001](system-requirements.md#sys-001) · [ADR-0002](../adr/0002-platform.md)

## SD-003

Treat Stingray as the primary external client.

[SYS-001](system-requirements.md#sys-001) · [ADR-0002](../adr/0002-platform.md)

## SD-004

Allow Core to operate independently of Stingray.

[SYS-001](system-requirements.md#sys-001) · [ADR-0002](../adr/0002-platform.md)

## SD-005

External applications select the command source.

[SYS-002](system-requirements.md#sys-002) · [ADR-0002](../adr/0002-platform.md)

## SD-006

Support multiple motion control modes.

[SYS-002](system-requirements.md#sys-002) · [ADR-0002](../adr/0002-platform.md)

## SD-007

Maintain a shared system architecture with separate Core and firmware implementations.

[ICD-001](system-requirements.md#icd-001) · [ADR-0002](../adr/0002-platform.md)

## SD-008

Specify embedded behavior through contracts.

[ICD-001](system-requirements.md#icd-001) · [ADR-0002](../adr/0002-platform.md)

## SD-009

Open-loop motion uses no feedback on actual velocity.

[MOT-001](system-requirements.md#mot-001) · [ADR-0002](../adr/0002-platform.md)

## SD-010

Support standard modes and permitted mixed combinations.

[MOT-001](system-requirements.md#mot-001) · [ADR-0002](../adr/0002-platform.md)

## SD-011

Dynamic positioning accepts a target position and orientation.

[MOT-001](system-requirements.md#mot-001) · [ADR-0002](../adr/0002-platform.md)

## SD-012

The external client converts relative offsets into target points.

[MOT-001](system-requirements.md#mot-001) · [ADR-0002](../adr/0002-platform.md)

## SD-013

Support depth control and altitude control.

[MOT-001](system-requirements.md#mot-001) · [ADR-0002](../adr/0002-platform.md)

## SD-014

Allow the other vertical quantity to act as a safety constraint where applicable.

[MOT-001](system-requirements.md#mot-001) · [ADR-0002](../adr/0002-platform.md)

## SD-015

Expose only operational motion modes to public clients.

[SYS-003](system-requirements.md#sys-003) · [ADR-0002](../adr/0002-platform.md)

## SD-016

Exclude direct wrench and individual thruster commands from the public motion API.

[SYS-003](system-requirements.md#sys-003) · [ADR-0002](../adr/0002-platform.md)

## SD-017

Support fully and partially actuated vehicles.

[ARC-001](system-requirements.md#arc-001) · [ADR-0002](../adr/0002-platform.md)

## SD-018

Declare controllable degrees of freedom per profile.

[ARC-001](system-requirements.md#arc-001) · [ADR-0002](../adr/0002-platform.md)

## SD-019

Abstract auxiliary actuator hardware.

[AUX-001](system-requirements.md#aux-001) · [ADR-0002](../adr/0002-platform.md)

## SD-020

Separate controllers by actuator function.

[AUX-001](system-requirements.md#aux-001) · [ADR-0002](../adr/0002-platform.md)

## SD-021

Configure vehicles built from supported components without generic source changes.

[ARC-002](system-requirements.md#arc-002) · [ADR-0002](../adr/0002-platform.md)

## SD-022

Allow extensions for new hardware and algorithms.

[ARC-002](system-requirements.md#arc-002) · [ADR-0002](../adr/0002-platform.md)

## SD-023

Use an extensible physical description.

[ARC-003](system-requirements.md#arc-003) · [ADR-0002](../adr/0002-platform.md)

## SD-024

Require physical parameters according to enabled functions and algorithms.

[ARC-003](system-requirements.md#arc-003) · [ADR-0002](../adr/0002-platform.md)

## SD-025

Declare supported capabilities in configuration.

[ARC-004](system-requirements.md#arc-004) · [ADR-0002](../adr/0002-platform.md)

## SD-026

Check availability at startup and during operation.

[ARC-004](system-requirements.md#arc-004) · [ADR-0002](../adr/0002-platform.md)

## SD-027

Use normalized open-loop inputs.

[MOT-002](system-requirements.md#mot-002) · [ADR-0003](../adr/0003-motion.md)

## SD-028

Keep stabilized surge and sway open-loop.

[MOT-002](system-requirements.md#mot-002) · [ADR-0003](../adr/0003-motion.md)

## SD-029

Distinguish water-relative and ground-relative velocity.

[EST-001](system-requirements.md#est-001) · [ADR-0003](../adr/0003-motion.md)

## SD-030

Disable dynamic and hydrostatic compensation in fully open-loop mode.

[EST-001](system-requirements.md#est-001) · [ADR-0003](../adr/0003-motion.md)

## SD-031

External applications shape smooth setpoint profiles.

[MOT-003](system-requirements.md#mot-003) · [ADR-0003](../adr/0003-motion.md)

## SD-032

Use normalized surge and sway in stabilized mode.

[MOT-003](system-requirements.md#mot-003) · [ADR-0003](../adr/0003-motion.md)

## SD-033

Use velocity estimates for state, telemetry and internal control as needed.

[EST-002](system-requirements.md#est-002) · [ADR-0003](../adr/0003-motion.md)

## SD-034

Exclude a separate public closed-loop velocity mode from current scope.

[EST-002](system-requirements.md#est-002) · [ADR-0003](../adr/0003-motion.md)

## SD-035

Select compensation by vehicle configuration and mode.

[MOT-004](system-requirements.md#mot-004) · [ADR-0003](../adr/0003-motion.md)

## SD-036

Pass physical forces and moments from motion control to allocation.

[MOT-004](system-requirements.md#mot-004) · [ADR-0003](../adr/0003-motion.md)

## SD-037

Represent mixed commands with a common structure and standard profiles.

[MOT-004](system-requirements.md#mot-004) · [ADR-0003](../adr/0003-motion.md)

## SD-038

Validate mode combinations against vehicle capabilities.

[MOT-004](system-requirements.md#mot-004) · [ADR-0003](../adr/0003-motion.md)

## SD-039

Use forward, right, down (FRD) body axes.

[ARC-005](system-requirements.md#arc-005) · [ADR-0004](../adr/0004-frames.md)

## SD-040

Use north, east, down (NED) for geographically referenced navigation.

[ARC-005](system-requirements.md#arc-005) · [ADR-0004](../adr/0004-frames.md)

## SD-041

Use tf2 and explicit conversions for ROS interoperability.

[ARC-005](system-requirements.md#arc-005) · [ADR-0004](../adr/0004-frames.md)

## SD-042

Anchor body coordinates to a fixed structural reference.

[ARC-005](system-requirements.md#arc-005) · [ADR-0004](../adr/0004-frames.md)

## SD-043

Describe mass and buoyancy centers relative to that reference.

[ARC-005](system-requirements.md#arc-005) · [ADR-0004](../adr/0004-frames.md)

## SD-044

Depth increases downward from the surface.

[ARC-006](system-requirements.md#arc-006) · [ADR-0004](../adr/0004-frames.md)

## SD-045

Altitude increases upward from the seabed.

[ARC-006](system-requirements.md#arc-006) · [ADR-0004](../adr/0004-frames.md)

## SD-046

Use roll, pitch and yaw for individual attitude setpoints.

[ARC-006](system-requirements.md#arc-006) · [ADR-0004](../adr/0004-frames.md)

## SD-047

Use quaternions for full attitude estimates and tf2 transforms.

[ARC-006](system-requirements.md#arc-006) · [ADR-0004](../adr/0004-frames.md)

## SD-048

Allow algorithms to select their internal orientation representation.

[ARC-006](system-requirements.md#arc-006) · [ADR-0004](../adr/0004-frames.md)

## SD-049

Apply the right-hand rule to positive rotations.

[ARC-007](system-requirements.md#arc-007) · [ADR-0004](../adr/0004-frames.md)

## SD-050

Support different heading references and identify the active reference.

[ARC-007](system-requirements.md#arc-007) · [ADR-0004](../adr/0004-frames.md)

## SD-051

Support local and externally referenced navigation origins.

[ARC-007](system-requirements.md#arc-007) · [ADR-0004](../adr/0004-frames.md)

## SD-052

Express wrench about the fixed FRD body origin.

[ARC-007](system-requirements.md#arc-007) · [ADR-0004](../adr/0004-frames.md)

## SD-053

Use SI on physical software interfaces.

[SYS-004](system-requirements.md#sys-004) · [ADR-0004](../adr/0004-frames.md)

## SD-054

Convert device units at hardware boundaries.

[SYS-004](system-requirements.md#sys-004) · [ADR-0004](../adr/0004-frames.md)

## SD-055

Use modular state estimation.

[EST-003](system-requirements.md#est-003) · [ADR-0005](../adr/0005-state.md)

## SD-056

Accept ready-made estimates from devices.

[EST-003](system-requirements.md#est-003) · [ADR-0005](../adr/0005-state.md)

## SD-057

Support multi-source fusion.

[EST-003](system-requirements.md#est-003) · [ADR-0005](../adr/0005-state.md)

## SD-058

Allow estimator replacement.

[EST-003](system-requirements.md#est-003) · [ADR-0005](../adr/0005-state.md)

## SD-059

Use an extensible state model.

[EST-003](system-requirements.md#est-003) · [ADR-0005](../adr/0005-state.md)

## SD-060

Determine variable availability from configuration and runtime conditions.

[EST-003](system-requirements.md#est-003) · [ADR-0005](../adr/0005-state.md)

## SD-061

Separate initial sensor support from extension capabilities.

[EST-004](system-requirements.md#est-004) · [ADR-0005](../adr/0005-state.md)

## SD-062

Accept external estimates of position, orientation and motion.

[EST-004](system-requirements.md#est-004) · [ADR-0005](../adr/0005-state.md)

## SD-063

Support single-source, redundant and fused strategies.

[EST-004](system-requirements.md#est-004) · [ADR-0005](../adr/0005-state.md)

## SD-064

Select measurement strategy by profile and algorithm.

[EST-004](system-requirements.md#est-004) · [ADR-0005](../adr/0005-state.md)

## SD-065

Initial sensor classes include IMU/AHRS, depth, pressure, DVL and altimeter.

[SENS-001](system-requirements.md#sens-001) · [ADR-0005](../adr/0005-state.md)

## SD-066

Distribute processing across devices, adapters and Core.

[SENS-001](system-requirements.md#sens-001) · [ADR-0005](../adr/0005-state.md)

## SD-067

Accept raw measurements and derived physical quantities.

[SENS-001](system-requirements.md#sens-001) · [ADR-0005](../adr/0005-state.md)

## SD-068

Prefer the physical measurement timestamp.

[SENS-002](system-requirements.md#sens-002) · [ADR-0005](../adr/0005-state.md)

## SD-069

Preserve reception time and account for timestamp quality.

[SENS-002](system-requirements.md#sens-002) · [ADR-0005](../adr/0005-state.md)

## SD-070

Assign calibration responsibility by type.

[SENS-003](system-requirements.md#sens-003) · [ADR-0005](../adr/0005-state.md)

## SD-071

Store extrinsic calibration in the vehicle description.

[SENS-003](system-requirements.md#sens-003) · [ADR-0005](../adr/0005-state.md)

## SD-072

Support necessary operational calibration procedures.

[SENS-003](system-requirements.md#sens-003) · [ADR-0005](../adr/0005-state.md)

## SD-073

Represent validity with discrete state and available quantitative quality data.

[SENS-003](system-requirements.md#sens-003) · [ADR-0005](../adr/0005-state.md)

## SD-074

Support fixed-direction thrusters.

[ALLOC-001](system-requirements.md#alloc-001) · [ADR-0006](../adr/0006-allocation.md)

## SD-075

Generate the effectiveness matrix from vehicle geometry.

[ALLOC-001](system-requirements.md#alloc-001) · [ADR-0006](../adr/0006-allocation.md)

## SD-076

Accept an explicitly configured matrix.

[ALLOC-001](system-requirements.md#alloc-001) · [ADR-0006](../adr/0006-allocation.md)

## SD-077

Output normalized physical thrust requests per thruster.

[ALLOC-002](system-requirements.md#alloc-002) · [ADR-0006](../adr/0006-allocation.md)

## SD-078

Hardware owns thruster characteristics.

[ALLOC-002](system-requirements.md#alloc-002) · [ADR-0006](../adr/0006-allocation.md)

## SD-079

Obtain physical limits from hardware.

[ALLOC-002](system-requirements.md#alloc-002) · [ADR-0006](../adr/0006-allocation.md)

## SD-080

Support extensible static and dynamic constraints.

[ALLOC-002](system-requirements.md#alloc-002) · [ADR-0006](../adr/0006-allocation.md)

## SD-081

Normalize against nominal thrust characteristics.

[ALLOC-003](system-requirements.md#alloc-003) · [ADR-0006](../adr/0006-allocation.md)

## SD-082

Keep normalization scale constant under temporary derating.

[ALLOC-003](system-requirements.md#alloc-003) · [ADR-0006](../adr/0006-allocation.md)

## SD-083

Accept an explicit effectiveness matrix.

[ALLOC-003](system-requirements.md#alloc-003) · [ADR-0006](../adr/0006-allocation.md)

## SD-084

Accept a precomputed allocation matrix.

[ALLOC-003](system-requirements.md#alloc-003) · [ADR-0006](../adr/0006-allocation.md)

## SD-085

Use proportional scaling for infeasible demands where direction is realizable.

[ALLOC-004](system-requirements.md#alloc-004) · [ADR-0006](../adr/0006-allocation.md)

## SD-086

A confirmed thruster failure ends normal control and invokes safety management.

[ALLOC-004](system-requirements.md#alloc-004) · [ADR-0006](../adr/0006-allocation.md)

## SD-087

Automatic redistribution after failure is outside required scope.

[ALLOC-004](system-requirements.md#alloc-004) · [ADR-0006](../adr/0006-allocation.md)

## SD-088

Return only a saturation flag as allocation feedback to motion control.

[ALLOC-004](system-requirements.md#alloc-004) · [ADR-0006](../adr/0006-allocation.md)

## SD-089

Support discrete and continuous auxiliary devices.

[AUX-002](system-requirements.md#aux-002) · [ADR-0007](../adr/0007-auxiliary.md)

## SD-090

Add concrete device classes as needed.

[AUX-002](system-requirements.md#aux-002) · [ADR-0007](../adr/0007-auxiliary.md)

## SD-091

Expose functional device operations.

[AUX-002](system-requirements.md#aux-002) · [ADR-0007](../adr/0007-auxiliary.md)

## SD-092

Use ros2_control as the default auxiliary infrastructure.

[AUX-002](system-requirements.md#aux-002) · [ADR-0007](../adr/0007-auxiliary.md)

## SD-093

Allow justified specialized ROS components.

[AUX-002](system-requirements.md#aux-002) · [ADR-0007](../adr/0007-auxiliary.md)

## SD-094

Use typed interfaces per device class.

[AUX-002](system-requirements.md#aux-002) · [ADR-0007](../adr/0007-auxiliary.md)

## SD-095

Configure instance names.

[AUX-002](system-requirements.md#aux-002) · [ADR-0007](../adr/0007-auxiliary.md)

## SD-096

Assign individual safety policies by device role and vehicle.

[AUX-002](system-requirements.md#aux-002) · [ADR-0007](../adr/0007-auxiliary.md)

## SD-097

Allow mixed hardware topologies.

[HW-001](system-requirements.md#hw-001) · [ADR-0008](../adr/0008-hardware.md)

## SD-098

Support one or more MCUs and directly attached devices.

[HW-001](system-requirements.md#hw-001) · [ADR-0008](../adr/0008-hardware.md)

## SD-099

Partition hardware by functional and physical boundaries.

[HW-001](system-requirements.md#hw-001) · [ADR-0008](../adr/0008-hardware.md)

## SD-100

Separate hardware interface, device adapter, protocol and transport responsibilities.

[HW-001](system-requirements.md#hw-001) · [ADR-0008](../adr/0008-hardware.md)

## SD-101

Allow synchronous and asynchronous exchange according to device timing.

[HW-002](system-requirements.md#hw-002) · [ADR-0008](../adr/0008-hardware.md)

## SD-102

Keep potentially blocking operations off critical control paths.

[HW-002](system-requirements.md#hw-002) · [ADR-0008](../adr/0008-hardware.md)

## SD-103

Govern firmware interactions through versioned interface control documents (ICDs).

[ICD-002](system-requirements.md#icd-002) · [ADR-0008](../adr/0008-hardware.md)

## SD-104

Specify data, behavior, timing, safety, compatibility and verification in each ICD.

[ICD-002](system-requirements.md#icd-002) · [ADR-0008](../adr/0008-hardware.md)

## SD-105

Classify devices by system and capability dependencies.

[HW-003](system-requirements.md#hw-003) · [ADR-0008](../adr/0008-hardware.md)

## SD-106

Assess missing devices against dependent functions.

[HW-003](system-requirements.md#hw-003) · [ADR-0008](../adr/0008-hardware.md)

## SD-107

Authorize actuator groups independently.

[SAFE-001](system-requirements.md#safe-001) · [ADR-0008](../adr/0008-hardware.md)

## SD-108

Require explicit authorization for thruster activation.

[SAFE-001](system-requirements.md#safe-001) · [ADR-0008](../adr/0008-hardware.md)

## SD-109

Reconnect communications automatically.

[SAFE-001](system-requirements.md#safe-001) · [ADR-0008](../adr/0008-hardware.md)

## SD-110

Require checks and renewed activation after communication loss before actuator operation resumes.

[SAFE-001](system-requirements.md#safe-001) · [ADR-0008](../adr/0008-hardware.md)

## SD-111

Check contract version and device capabilities for compatibility.

[HW-004](system-requirements.md#hw-004) · [ADR-0008](../adr/0008-hardware.md)

## SD-112

Distinguish firmware version from contract version.

[HW-004](system-requirements.md#hw-004) · [ADR-0008](../adr/0008-hardware.md)

## SD-113

Combine logical identity, connection and available identification data.

[HW-004](system-requirements.md#hw-004) · [ADR-0008](../adr/0008-hardware.md)

## SD-114

Keep device role separate from physical connection parameters.

[HW-004](system-requirements.md#hw-004) · [ADR-0008](../adr/0008-hardware.md)

## SD-115

Use layered safety management.

[SAFE-002](system-requirements.md#safe-002) · [ADR-0009](../adr/0009-safety.md)

## SD-116

Components own local checks and assigned protections.

[SAFE-002](system-requirements.md#safe-002) · [ADR-0009](../adr/0009-safety.md)

## SD-117

Coordinate system constraints, authorizations and responses centrally.

[SAFE-002](system-requirements.md#safe-002) · [ADR-0009](../adr/0009-safety.md)

## SD-118

Allow operators or authorized external systems to request activation according to configuration.

[SAFE-002](system-requirements.md#safe-002) · [ADR-0009](../adr/0009-safety.md)

## SD-119

Separate safety management operations from motion commands.

[SAFE-003](system-requirements.md#safe-003) · [ADR-0009](../adr/0009-safety.md)

## SD-120

Distinguish activation, deactivation, acknowledgement and recovery requests.

[SAFE-003](system-requirements.md#safe-003) · [ADR-0009](../adr/0009-safety.md)

## SD-121

Provide distinct emergency intervention functionality.

[SAFE-003](system-requirements.md#safe-003) · [ADR-0009](../adr/0009-safety.md)

## SD-122

Allocate independent hardware protections according to hazard analysis.

[SAFE-003](system-requirements.md#safe-003) · [ADR-0009](../adr/0009-safety.md)

## SD-123

Provide a common platform safety model.

[SAFE-004](system-requirements.md#safe-004) · [ADR-0009](../adr/0009-safety.md)

## SD-124

Define safety policy per vehicle configuration.

[SAFE-004](system-requirements.md#safe-004) · [ADR-0009](../adr/0009-safety.md)

## SD-125

Separate diagnostic severity from safety impact.

[SAFE-004](system-requirements.md#safe-004) · [ADR-0009](../adr/0009-safety.md)

## SD-126

Evaluate consequences by configuration and active functions.

[SAFE-004](system-requirements.md#safe-004) · [ADR-0009](../adr/0009-safety.md)

## SD-127

Use the extensible F-01 through F-13 classification.

[SAFE-004](system-requirements.md#safe-004) · [ADR-0009](../adr/0009-safety.md)

## SD-128

Determine applicable fault categories per profile.

[SAFE-004](system-requirements.md#safe-004) · [ADR-0009](../adr/0009-safety.md)

## SD-129

Support an extensible fault lifecycle.

[SAFE-005](system-requirements.md#safe-005) · [ADR-0009](../adr/0009-safety.md)

## SD-130

Distinguish detection, confirmation, condition clearance, acknowledgement and recovery.

[SAFE-005](system-requirements.md#safe-005) · [ADR-0009](../adr/0009-safety.md)

## SD-131

Represent fault impact hierarchically.

[SAFE-005](system-requirements.md#safe-005) · [ADR-0009](../adr/0009-safety.md)

## SD-132

Maintain a system hazard log.

[SAFE-006](system-requirements.md#safe-006) · [ADR-0009](../adr/0009-safety.md)

## SD-133

Trace hazards to safety requirements, component specifications and evidence.

[SAFE-006](system-requirements.md#safe-006) · [ADR-0009](../adr/0009-safety.md)

## SD-134

Represent vehicle state hierarchically.

[SAFE-007](system-requirements.md#safe-007) · [ADR-0009](../adr/0009-safety.md)

## SD-135

Distinguish lifecycle, safety, authorization, health and capability availability.

[SAFE-007](system-requirements.md#safe-007) · [ADR-0009](../adr/0009-safety.md)

## SD-136

Support explicitly defined degraded modes.

[SAFE-007](system-requirements.md#safe-007) · [ADR-0009](../adr/0009-safety.md)

## SD-137

Determine permitted degraded operation per configuration.

[SAFE-007](system-requirements.md#safe-007) · [ADR-0009](../adr/0009-safety.md)

## SD-138

Allow multiple safe states per configuration.

[SAFE-008](system-requirements.md#safe-008) · [ADR-0009](../adr/0009-safety.md)

## SD-139

Select applicable safe states based on hazard analysis and context.

[SAFE-008](system-requirements.md#safe-008) · [ADR-0009](../adr/0009-safety.md)

## SD-140

Assign recovery policy by fault class.

[SAFE-008](system-requirements.md#safe-008) · [ADR-0009](../adr/0009-safety.md)

## SD-141

Separate technical recovery from permission to operate.

[SAFE-008](system-requirements.md#safe-008) · [ADR-0009](../adr/0009-safety.md)

## SD-142

Use multiple levels of pre-activation checks.

[SAFE-009](system-requirements.md#safe-009) · [ADR-0009](../adr/0009-safety.md)

## SD-143

Combine platform checks with vehicle, subsystem and capability checks.

[SAFE-009](system-requirements.md#safe-009) · [ADR-0009](../adr/0009-safety.md)

## SD-144

Use a layered safety verification strategy.

[VER-001](system-requirements.md#ver-001) · [ADR-0009](../adr/0009-safety.md)

## SD-145

Assign verification methods and required evidence to each requirement.

[VER-001](system-requirements.md#ver-001) · [ADR-0009](../adr/0009-safety.md)

## SD-146

Allow independent fault handling tests at component level.

[VER-001](system-requirements.md#ver-001) · [ADR-0009](../adr/0009-safety.md)

## SD-147

Support reusable system fault scenarios.

[VER-001](system-requirements.md#ver-001) · [ADR-0009](../adr/0009-safety.md)

## SD-148

Verify Core, firmware and emulators against common ICD requirements.

[VER-002](system-requirements.md#ver-002) · [ADR-0009](../adr/0009-safety.md)

## SD-149

Maintain traceable verification evidence.

[VER-002](system-requirements.md#ver-002) · [ADR-0009](../adr/0009-safety.md)

## SD-150

Distinguish implementation completion from operational readiness.

[VER-002](system-requirements.md#ver-002) · [ADR-0009](../adr/0009-safety.md)

## SD-151

Assess integration, hardware test and operational readiness separately.

[VER-002](system-requirements.md#ver-002) · [ADR-0009](../adr/0009-safety.md)

## SD-152

Place primary Core components on one onboard computer.

[ARC-008](system-requirements.md#arc-008) · [ADR-0001](../adr/0001-core-host.md)

## SD-153

Run motion control and allocation in one Controller Manager.

[ARC-008](system-requirements.md#arc-008) · [ADR-0001](../adr/0001-core-host.md)

## SD-154

Use a shared ros2_control update cycle.

[ARC-008](system-requirements.md#arc-008) · [ADR-0001](../adr/0001-core-host.md)

## SD-155

Allow independent and local estimator components.

[ARC-008](system-requirements.md#arc-008) · [ADR-0001](../adr/0001-core-host.md)

## SD-156

Choose process boundaries by isolation and timing needs.

[ARC-008](system-requirements.md#arc-008) · [ADR-0001](../adr/0001-core-host.md)

## SD-157

Target standard Linux.

[ARC-009](system-requirements.md#arc-009) · [ADR-0001](../adr/0001-core-host.md)

## SD-158

Do not require PREEMPT_RT.

[ARC-009](system-requirements.md#arc-009) · [ADR-0001](../adr/0001-core-host.md)

## SD-159

Run all Core runtime components on one onboard computer.

[ARC-009](system-requirements.md#arc-009) · [ADR-0001](../adr/0001-core-host.md)

## SD-160

Allow external applications on separate computers.

[ARC-009](system-requirements.md#arc-009) · [ADR-0001](../adr/0001-core-host.md)

## SD-161

Classify timing per execution path.

[TIM-001](system-requirements.md#tim-001) · [ADR-0010](../adr/0010-time.md)

## SD-162

Run motion control and allocation at the same rate.

[TIM-001](system-requirements.md#tim-001) · [ADR-0010](../adr/0010-time.md)

## SD-163

Allow independent rates and event-driven execution elsewhere.

[TIM-001](system-requirements.md#tim-001) · [ADR-0010](../adr/0010-time.md)

## SD-164

Use ROS Time as the common platform time model, scoped by SD-169 and SD-170.

[TIM-002](system-requirements.md#tim-002) · [ADR-0010](../adr/0010-time.md)

## SD-165

Formalize timing requirements in timing contracts.

[TIM-002](system-requirements.md#tim-002) · [ADR-0010](../adr/0010-time.md)

## SD-166

Configure runtime parameters within justified limits.

[TIM-002](system-requirements.md#tim-002) · [ADR-0010](../adr/0010-time.md)

## SD-167

Adopt centralized Core deployment permanently.

[ARC-010](system-requirements.md#arc-010) · [ADR-0001](../adr/0001-core-host.md)

## SD-168

Amend Constitution VIII for centralized Core and distributed integration.

[ARC-010](system-requirements.md#arc-010) · [ADR-0001](../adr/0001-core-host.md)

## SD-169

Use ROS Time for public time semantics.

[TIM-003](system-requirements.md#tim-003) · [ADR-0010](../adr/0010-time.md)

## SD-170

Allow monotonic clocks for physical elapsed intervals.

[TIM-003](system-requirements.md#tim-003) · [ADR-0010](../adr/0010-time.md)

## SD-171

Separate public and internal interfaces.

[ARC-011](system-requirements.md#arc-011) · [ADR-0011](../adr/0011-interfaces.md)

## SD-172

Assign one ROS domain per vehicle.

[ARC-011](system-requirements.md#arc-011) · [ADR-0011](../adr/0011-interfaces.md)

## SD-173

Start with standard ROS 2 QoS defaults.

[ARC-011](system-requirements.md#arc-011) · [ADR-0011](../adr/0011-interfaces.md)

## SD-174

Aggregate distributed diagnostics centrally.

[DIAG-001](system-requirements.md#diag-001) · [ADR-0012](../adr/0012-observability.md)

## SD-175

Each component produces its own diagnostic data.

[DIAG-001](system-requirements.md#diag-001) · [ADR-0012](../adr/0012-observability.md)

## SD-176

Build on standard ROS 2 diagnostics.

[DIAG-001](system-requirements.md#diag-001) · [ADR-0012](../adr/0012-observability.md)

## SD-177

Add specialized contracts only for unmet semantics.

[DIAG-001](system-requirements.md#diag-001) · [ADR-0012](../adr/0012-observability.md)

## SD-178

Share health sources between diagnostics and safety.

[DIAG-002](system-requirements.md#diag-002) · [ADR-0012](../adr/0012-observability.md)

## SD-179

Separate safety decisions from diagnostic aggregation.

[DIAG-002](system-requirements.md#diag-002) · [ADR-0012](../adr/0012-observability.md)

## SD-180

Support extensible D-01 through D-16 categories.

[DIAG-002](system-requirements.md#diag-002) · [ADR-0012](../adr/0012-observability.md)

## SD-181

Determine diagnostic applicability by profile.

[DIAG-002](system-requirements.md#diag-002) · [ADR-0012](../adr/0012-observability.md)

## SD-182

Use stable machine-readable fault identifiers.

[DIAG-003](system-requirements.md#diag-003) · [ADR-0012](../adr/0012-observability.md)

## SD-183

Include available event context, source and description.

[DIAG-003](system-requirements.md#diag-003) · [ADR-0012](../adr/0012-observability.md)

## SD-184

Use standard ROS 2 logging.

[DIAG-004](system-requirements.md#diag-004) · [ADR-0012](../adr/0012-observability.md)

## SD-185

Configure logging frequency and detail.

[DIAG-004](system-requirements.md#diag-004) · [ADR-0012](../adr/0012-observability.md)

## SD-186

Bound critical-path logging according to timing constraints.

[DIAG-004](system-requirements.md#diag-004) · [ADR-0012](../adr/0012-observability.md)

## SD-187

Use rosbag2 for ROS data recording.

[DIAG-005](system-requirements.md#diag-005) · [ADR-0012](../adr/0012-observability.md)

## SD-188

Support configurable recording profiles.

[DIAG-005](system-requirements.md#diag-005) · [ADR-0012](../adr/0012-observability.md)

## SD-189

Separate system events from ordinary program logs.

[DIAG-005](system-requirements.md#diag-005) · [ADR-0012](../adr/0012-observability.md)

## SD-190

Associate experiments with software, firmware and vehicle revisions.

[DIAG-005](system-requirements.md#diag-005) · [ADR-0012](../adr/0012-observability.md)

## SD-191

Support replay for development and regression verification.

[DIAG-005](system-requirements.md#diag-005) · [ADR-0012](../adr/0012-observability.md)

## SD-192

Configure retention, rotation and storage limits.

[DIAG-005](system-requirements.md#diag-005) · [ADR-0012](../adr/0012-observability.md)

## SD-193

Expose system metrics and execution characteristics for analysis.

[DIAG-005](system-requirements.md#diag-005) · [ADR-0012](../adr/0012-observability.md)

## SD-194

Support multiple simulation and verification levels.

[VER-003](system-requirements.md#ver-003) · [ADR-0013](../adr/0013-verification.md)

## SD-195

Use mock hardware for interface and configuration checks.

[VER-003](system-requirements.md#ver-003) · [ADR-0013](../adr/0013-verification.md)

## SD-196

Support software-in-the-loop (SIL).

[VER-003](system-requirements.md#ver-003) · [ADR-0013](../adr/0013-verification.md)

## SD-197

Support hardware-in-the-loop (HIL).

[VER-003](system-requirements.md#ver-003) · [ADR-0013](../adr/0013-verification.md)

## SD-198

Provide embedded emulators based on ICDs.

[VER-003](system-requirements.md#ver-003) · [ADR-0013](../adr/0013-verification.md)

## SD-199

Allow control algorithms to be tested independently of hardware.

[VER-003](system-requirements.md#ver-003) · [ADR-0013](../adr/0013-verification.md)

## SD-200

Use agreed functional contracts across real and simulated components.

[VER-004](system-requirements.md#ver-004) · [ADR-0013](../adr/0013-verification.md)

## SD-201

Select hardware or simulation through configuration.

[VER-004](system-requirements.md#ver-004) · [ADR-0013](../adr/0013-verification.md)

## SD-202

Support reproducible test scenarios.

[VER-004](system-requirements.md#ver-004) · [ADR-0013](../adr/0013-verification.md)

## SD-203

Distinguish simulation results from physical evidence.

[VER-004](system-requirements.md#ver-004) · [ADR-0013](../adr/0013-verification.md)

## SD-204

Keep the physical simulator external to the Core runtime.

[VER-005](system-requirements.md#ver-005) · [ADR-0013](../adr/0013-verification.md)

## SD-205

Support integration with physical simulators.

[VER-005](system-requirements.md#ver-005) · [ADR-0013](../adr/0013-verification.md)

## SD-206

Allow reuse of vehicle physical parameters in simulation.

[VER-005](system-requirements.md#ver-005) · [ADR-0013](../adr/0013-verification.md)

## SD-207

Select the simulator through a separate architecture decision.

[VER-005](system-requirements.md#ver-005) · [ADR-0013](../adr/0013-verification.md)

## SD-208

Keep simulator dependencies optional for real deployment.

[VER-005](system-requirements.md#ver-005) · [ADR-0013](../adr/0013-verification.md)

## SD-209

Assign IDs and verifiable acceptance criteria to functional requirements.

[VER-006](system-requirements.md#ver-006) · [ADR-0013](../adr/0013-verification.md)

## SD-210

Separate unit, integration and system automation.

[VER-006](system-requirements.md#ver-006) · [ADR-0013](../adr/0013-verification.md)

## SD-211

Check configurations without physical hardware.

[VER-006](system-requirements.md#ver-006) · [ADR-0013](../adr/0013-verification.md)

## SD-212

Support interface contract tests.

[VER-006](system-requirements.md#ver-006) · [ADR-0013](../adr/0013-verification.md)

## SD-213

Include applicable regression checks for defects.

[VER-007](system-requirements.md#ver-007) · [ADR-0013](../adr/0013-verification.md)

## SD-214

Run applicable hardware-independent checks in CI.

[VER-007](system-requirements.md#ver-007) · [ADR-0013](../adr/0013-verification.md)

## SD-215

Link results to tested requirements.

[VER-007](system-requirements.md#ver-007) · [ADR-0013](../adr/0013-verification.md)

## SD-216

Document verification limitations.

[VER-007](system-requirements.md#ver-007) · [ADR-0013](../adr/0013-verification.md)
