# Feature Specification — Migrate NeoWelt sensor drivers

**Status** · Draft for approval  
**Date** · 2026-12-30  
**Tracking** · [Sensor integration and rosbag verification](https://github.com/Svvyppy/stingray_core2/issues/13)

## Scope

Bring the VN100 IMU, the NeoWelt depth source, and the Water Linked DVL A50 from the existing ROS stack to ROS 2 Jazzy. Make each sensor independently launchable and allow the NeoWelt profile to opt into it. State fusion and controller integration are outside this migration. Existing hardware-free profiles and launches must continue to work.

The NeoWelt description provides `imu_link`, `depth_link`, and `dvl_link`. Those frames describe mounting poses. A driver may use one of these frame IDs only when the measurement is expressed in its axes. Frame and mounting verification follow the [approved coordinate conventions](../../docs/architecture/coordinate-conventions.md) and [sensor integration requirements](../../docs/subsystems/sensor-integration.md).

## Source and acceptance by sensor

| Sensor | Candidate source | Acceptance |
| --- | --- | --- |
| VN100 | [Legacy VectorNav tree](https://github.com/hydronautics-team/stingray_core/tree/c91033a930087164d8ff8924957661af7c16c49e/src/stingray_core_sensors/vectornav), including `vectornav_msgs` and the VN100 configuration | A replayed observation produces `sensor_msgs/msg/Imu`. Check the orientation, angular rate and acceleration against a fixture with known axes and signs. Verify which clock is represented by the ROS timestamp and how unavailable orientation or uncertainty is exposed. |
| Depth | [Hydrolib link](https://github.com/hydronautics-team/stingray_core/blob/c91033a930087164d8ff8924957661af7c16c49e/src/stingray_core_communication/stingray_core_communication/src/pressure_link_node.cpp) and [legacy depth adapter](https://github.com/hydronautics-team/stingray_core/blob/c91033a930087164d8ff8924957661af7c16c49e/src/stingray_core_sensors/pressure_sensor/src/pressure_sensor.cpp) are the candidates used by the legacy ROV launch. The tree also has a direct [MS5837 I²C driver](https://github.com/hydronautics-team/stingray_core/tree/c91033a930087164d8ff8924957661af7c16c49e/src/stingray_core_sensors/ms5837_pressure_sensor). | Confirm the transport and measurement representation with a versioned firmware contract or a reference capture. A known reference sample produces the documented measurement in SI units. Legitimate zero, invalid input, and missing input are distinguishable. |
| DVL A50 | [dvl-a50](https://github.com/paagutie/dvl-a50/tree/2eed27e6c19674a2598b77d057f88d8ff03346ed) and [dvl_msgs](https://github.com/paagutie/dvl_msgs/tree/555525ebc027f4ca21fdd654a6f30cecd259772f) at the legacy gitlink revisions. | A hardware-free TCP fixture produces the expected body-relative sensor velocity, validity status and available beam data. A report without valid altitude cannot appear as a fresh altitude. Include fragmented and combined TCP reports, invalid reports, a dropped connection and a fresh report after recovery. Retain the distinction between device report time and host receipt time. |

## Requirements and verification

- **MIG-001** · Preserve source revisions and redistribution notices for drivers, message packages and third-party libraries. Resolve transitive dependencies reproducibly. Confirm Jazzy builds and package discovery on AMD64 and ARM64, per the [constitution](../../.specify/memory/constitution.md).
- **MIG-002** · Each opted-in driver has profile-owned connection settings and explicit frames, units, validity and timestamp semantics. Device I/O runs outside the control cycle. Follow [SENS-001–003](../../docs/system/system-requirements.md#sens-001) and record results against the [verification matrix](../../docs/verification/requirements-traceability.md). Verify with recorded samples or synthetic fixtures as appropriate.
- **MIG-003** · Reject or mark invalid malformed and stale measurements as defined by each approved contract. Preserve known valid zero and unknown uncertainty. Verify missing, delayed and invalid samples and recovery. Trace to [HAZ-002](../../docs/safety/hazard-log.md) and the affected SENS requirements.
- **MIG-004** · Availability of any device is optional. Run the existing profile and workspace checks without physical hardware. Verify each sensor independently with representative inputs. Record software-only evidence and physical results separately.
- **MIG-005** · Before making collected data available to a state estimator, document producer and consumer, representation and ranges, frames, timestamp provenance, freshness, timeout, QoS, and recovery. Endpoint names and operational timing follow the approved contract.

## Decisions for review

- **Depth source · NEEDS CLARIFICATION (Q-04, Q-05).** Confirm which board and firmware NeoWelt uses, and whether the link delivers an already converted depth or raw pressure. The legacy link labels its decoded unsigned value as millimetres. The legacy consumer divides the string value by 10 and turns large results into zero. The candidate [STM32 firmware](https://github.com/hydronautics-team/PressureSensor/blob/fbb123121e5e792d80bffeeddec248034009159b/Core/Src/main.cpp) writes a `uint32_t` from `getDepthMm()` to register 0, but its [pressure conversion](https://github.com/hydronautics-team/PressureSensor/blob/fbb123121e5e792d80bffeeddec248034009159b/Core/Inc/pressure_wrapper.h) divides a value named pascals by 9810. Confirm the full scaling against a reference measurement and the deployed firmware revision before adopting a host-side factor. A [CANopen firmware variant](https://github.com/hydronautics-team/Pressure_Sensor_CanOpen) also exists. Choose the transport based on the board running on NeoWelt.
- **Endpoints and timing · NEEDS CLARIFICATION (Q-01, Q-04, Q-07, Q-08).** Confirm axis mappings, timestamp sources, timeout and freshness limits, and ROS endpoint details from the profile and device evidence before wiring measurements into production consumers.
- **Dependency and build strategy.** The pinned DVL driver carries a nested JSON gitlink. Review use of a controlled system package or a pinned source revision. Review the VectorNav vendor-library notices before copying.
- **Physical verification.** Approved scope for a later bench check should identify the devices, firmware, ports and observable criteria. Record the test environment and any unverified configurations under [VER-001, VER-002, VER-006 and VER-007](../../docs/system/system-requirements.md#ver-001).
