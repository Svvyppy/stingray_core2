# Diagnostics and recording

Local components publish health for central aggregation using standard ROS diagnostics
where suitable. Specialized contracts cover gaps. Safety consumes health independently.
Keep stable machine IDs separate from descriptions, origin and contextual metadata.

| ID | Coverage | ID | Coverage |
|---|---|---|---|
| D-01 | System | D-09 | Actuators |
| D-02 | Components | D-10 | Power |
| D-03 | Hardware | D-11 | Environment |
| D-04 | Device communication | D-12 | Timing |
| D-05 | Sensors | D-13 | Compute resources |
| D-06 | Estimation | D-14 | Network |
| D-07 | Motion control | D-15 | Safety |
| D-08 | Allocation | D-16 | Configuration |

Use configurable ROS logs for software behavior and separate records for significant
events. rosbag2 profiles capture selected data for replay. Retain revision context,
performance metrics and storage policies. Minimal, operational and engineering profiles
are examples. Actual topic sets and storage budgets remain open.

## Requirement links

- [DIAG-001 — Aggregation](../system/system-requirements.md#diag-001)
- [DIAG-002 — Safety separation](../system/system-requirements.md#diag-002)
- [DIAG-003 — Event identity](../system/system-requirements.md#diag-003)
- [DIAG-004 — Program logs](../system/system-requirements.md#diag-004)
- [DIAG-005 — Recording](../system/system-requirements.md#diag-005)
