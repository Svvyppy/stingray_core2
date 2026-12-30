# Verification traceability

All checks are planned. No test execution, feature link or operational approval is claimed.
Follow each requirement to its SD sources and ADR. During feature work, link applicable
requirements to acceptance cases, evidence and hazards. A missing bound or policy blocks
the affected verdict. See the [evidence record](verification-strategy.md).

## CHECK-001

[SYS-001](../system/system-requirements.md#sys-001) — Replace Stingray with a test client on representative full and partial profiles. Confirm the same contracts expose their declared capabilities.

## CHECK-002

[SYS-002](../system/system-requirements.md#sys-002) — Inspect the command graph and submit authorized and invalid mock requests. Verify no mission selection or source arbitration occurs inside Core.

## CHECK-003

[ICD-001](../system/system-requirements.md#icd-001) — Compare both implementations with the same versioned contract cases and report divergent outcomes.

## CHECK-004

[MOT-001](../system/system-requirements.md#mot-001) — Exercise each supported mode in SIL. Check controlled quantities against the mode table and verify an unsupported combination cannot activate.

## CHECK-005

[SYS-003](../system/system-requirements.md#sys-003) — Inspect the published contract and integration graph for raw actuator entry points classified as public.

## CHECK-006

[ARC-001](../system/system-requirements.md#arc-001) — Compare full and partial fixtures. Verify the capability report distinguishes unsupported axes.

## CHECK-007

[AUX-001](../system/system-requirements.md#aux-001) — Replace the device adapter in a mock fixture and verify unchanged functional calls.

## CHECK-008

[ARC-002](../system/system-requirements.md#arc-002) — Load two distinct supported layouts with the same binaries and inspect extension boundaries.

## CHECK-009

[ARC-003](../system/system-requirements.md#arc-003) — Omit a required parameter and check that the dependent model cannot silently run with an invented value.

## CHECK-010

[ARC-004](../system/system-requirements.md#arc-004) — Remove a simulated dependency and verify availability changes without rewriting declared support.

## CHECK-011

[MOT-002](../system/system-requirements.md#mot-002) — Vary simulated velocity at a fixed open-loop demand and verify no velocity-error term enters the command. Check both compensation paths are disabled in full open-loop.

## CHECK-012

[EST-001](../system/system-requirements.md#est-001) — Feed distinct values for each reference and verify consumers retain the correct identity.

## CHECK-013

[MOT-003](../system/system-requirements.md#mot-003) — Review the public contract and trace a simulated input profile to the normalized command boundary.

## CHECK-014

[EST-002](../system/system-requirements.md#est-002) — Inspect exposed modes and verify a valid estimate is available to telemetry.

## CHECK-015

[MOT-004](../system/system-requirements.md#mot-004) — Compare approved profile fixtures, including an invalid combination. Verify compensation selection and force and moment units.

## CHECK-016

[ARC-005](../system/system-requirements.md#arc-005) — Check basis vectors and round trips with known transforms. Verify moving the modeled payload leaves the body origin unchanged.

## CHECK-017

[ARC-006](../system/system-requirements.md#arc-006) — Test known vertical displacements and equivalent attitude representations, accounting for quaternion sign equivalence.

## CHECK-018

[ARC-007](../system/system-requirements.md#arc-007) — Check positive rotations and moments with independent fixtures. Verify local and geographic references remain distinguishable.

## CHECK-019

[SYS-004](../system/system-requirements.md#sys-004) — Trace known raw values through adapters and compare with independent SI expectations.

## CHECK-020

[EST-003](../system/system-requirements.md#est-003) — Swap estimator fixtures and compare present zero with missing state. Verify consumers can distinguish them.

## CHECK-021

[EST-004](../system/system-requirements.md#est-004) — Exercise all three strategies with labeled recordings and compare provenance and output validity against each fixture.

## CHECK-022

[SENS-001](../system/system-requirements.md#sens-001) — Use fixtures for each class and verify conversions occur once at the documented boundary.

## CHECK-023

[SENS-002](../system/system-requirements.md#sens-002) — Replay delayed and untimestamped samples and verify receipt time is distinguishable from measured acquisition time.

## CHECK-024

[SENS-003](../system/system-requirements.md#sens-003) — Trace calibration sources and verify unknown uncertainty is distinguishable from measured zero.

## CHECK-025

[ALLOC-001](../system/system-requirements.md#alloc-001) — Compare the generated model with an independently calculated fixture and load an explicit equivalent.

## CHECK-026

[ALLOC-002](../system/system-requirements.md#alloc-002) — Vary simulated limits and check the output respects each declared bound while hardware retains the device conversion.

## CHECK-027

[ALLOC-003](../system/system-requirements.md#alloc-003) — Exercise tagged matrices on equivalent fixtures. Check an attainable fixed thrust retains its normalized meaning after derating.

## CHECK-028

[ALLOC-004](../system/system-requirements.md#alloc-004) — Check proportionality for a nonzero feasible direction under saturation. Inject a confirmed fault in simulation and verify the safety handoff.

## CHECK-029

[AUX-002](../system/system-requirements.md#aux-002) — Exercise two named instances independently and inspect policy coverage and any exception rationale.

## CHECK-030

[HW-001](../system/system-requirements.md#hw-001) — Review component ownership and run simulated topology fixtures with interchangeable transports.

## CHECK-031

[HW-002](../system/system-requirements.md#hw-002) — Delay a transport emulator and compare control timing against the approved contract.

## CHECK-032

[ICD-002](../system/system-requirements.md#icd-002) — Review each contract against the ICD checklist and flag fields without an approved disposition.

## CHECK-033

[HW-003](../system/system-requirements.md#hw-003) — Remove each dependency class in a fixture and compare readiness against the profile.

## CHECK-034

[SAFE-001](../system/system-requirements.md#safe-001) — Simulate disconnect and reconnect. Verify telemetry can recover while prior actuator permissions cannot restart operation.

## CHECK-035

[HW-004](../system/system-requirements.md#hw-004) — Simulate a swapped device and incompatible contract. Verify neither is silently accepted as the expected device.

## CHECK-036

[SAFE-002](../system/system-requirements.md#safe-002) — Review hazard allocation and test authorized and unauthorized requests with mock groups.

## CHECK-037

[SAFE-003](../system/system-requirements.md#safe-003) — Verify no ordinary motion request grants authorization and review evidence for each allocated independent protection.

## CHECK-038

[SAFE-004](../system/system-requirements.md#safe-004) — Compare the same fault in two operating contexts and check classifications against reviewed policies.

## CHECK-039

[SAFE-005](../system/system-requirements.md#safe-005) — Replay distinct event orders and verify acknowledgement alone does not clear a persisting condition or authorize restart.

## CHECK-040

[SAFE-006](../system/system-requirements.md#safe-006) — Trace each reviewed hazard forward and each safety test backward. Report missing links explicitly.

## CHECK-041

[SAFE-007](../system/system-requirements.md#safe-007) — Check independence of state dimensions and reject an unapproved degraded combination in a simulated profile.

## CHECK-042

[SAFE-008](../system/system-requirements.md#safe-008) — Review scenario-to-state mappings and verify technical recovery alone cannot grant permission.

## CHECK-043

[SAFE-009](../system/system-requirements.md#safe-009) — Fail each layer separately in a fixture and verify the dependent authorization remains blocked.

## CHECK-044

[VER-001](../system/system-requirements.md#ver-001) — Review method coverage and compare local and integrated results for mapped fault cases.

## CHECK-045

[VER-002](../system/system-requirements.md#ver-002) — Audit verdicts by implementation and verify that software success alone never records operational approval.

## CHECK-046

[ARC-008](../system/system-requirements.md#arc-008) — Inspect the runtime graph and trace execution order over consecutive update cycles.

## CHECK-047

[ARC-009](../system/system-requirements.md#arc-009) — Inspect host placement, exercise a remote test client and verify the internal loop does not require network calls to it.

## CHECK-048

[TIM-001](../system/system-requirements.md#tim-001) — Review classifications and compare observed invocation sequences to the declared rate relationships.

## CHECK-049

[TIM-002](../system/system-requirements.md#tim-002) — Inspect contracts and check acceptance and rejection of settings against approved bounds.

## CHECK-050

[ARC-010](../system/system-requirements.md#arc-010) — Compare the deployment diagram and constitutional scope with ADR-0001.

## CHECK-051

[TIM-003](../system/system-requirements.md#tim-003) — Replay with paused and discontinuous ROS Time and inspect the behavior of each declared clock domain.

## CHECK-052

[ARC-011](../system/system-requirements.md#arc-011) — Inspect graph boundaries and verify endpoint compatibility, domain separation and default QoS against required semantics.

## CHECK-053

[DIAG-001](../system/system-requirements.md#diag-001) — Trace a device event through local and aggregate reports and inspect extension rationale.

## CHECK-054

[DIAG-002](../system/system-requirements.md#diag-002) — Disable the diagnostic aggregator in simulation and verify the safety consumer still receives its required signals.

## CHECK-055

[DIAG-003](../system/system-requirements.md#diag-003) — Compare events across instances and repeated runs for stable identity and distinct source metadata.

## CHECK-056

[DIAG-004](../system/system-requirements.md#diag-004) — Exercise logging under load and compare rates and execution times to configured budgets.

## CHECK-057

[DIAG-005](../system/system-requirements.md#diag-005) — Record and replay a fixture, inspect revision metadata and verify rotation and retention against the selected profile.

## CHECK-058

[VER-003](../system/system-requirements.md#ver-003) — Review the test inventory for each level and distinguish missing facilities from executed procedures.

## CHECK-059

[VER-004](../system/system-requirements.md#ver-004) — Repeat a recorded fixture and compare observable outputs using declared criteria. Check evidence labels.

## CHECK-060

[VER-005](../system/system-requirements.md#ver-005) — Inspect dependencies and verify a hardware deployment configuration resolves without simulation packages.

## CHECK-061

[VER-006](../system/system-requirements.md#ver-006) — Review coverage by level and check that configuration tests have no physical dependency.

## CHECK-062

[VER-007](../system/system-requirements.md#ver-007) — Audit a change from requirement through CI and regression evidence, including documented exclusions.
