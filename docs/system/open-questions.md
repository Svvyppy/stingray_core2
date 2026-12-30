# Open engineering decisions

All rows are **NEEDS CLARIFICATION**. Resolve affected items before dependent work.
No suggested value in legacy documentation is adopted by default.

| ID | Decision still needed | Affects |
|---|---|---|
| Q-01 | Exact TF tree, FUR migration, Euler sequence, wrapping, heading and origin reset | ARC-005–007 |
| Q-02 | Axis ranges, conversion models, legal mixed modes and secondary vertical constraints | MOT-001–004 |
| Q-03 | Matrix ordering, precedence, checks, nominal ranges, unreachable directions and dynamic limits | ALLOC-001–004 |
| Q-04 | State fields, estimator choice, uncertainty, calibration and reference points for vertical data | EST and SENS |
| Q-05 | Real boards, sensors, auxiliary classes, channels, device identity fallback, protocols and ICDs | AUX, HW and ICD |
| Q-06 | Actual hazard analysis, confirmation criteria, safe outputs, emergency paths and restart authorization | SAFE and HAZ |
| Q-07 | Per-path timing classes, budgets, clock alignment, discontinuities and missed deadlines | TIM |
| Q-08 | ROS endpoint names and types, default QoS compatibility, domain IDs and client authorization | ARC-011 |
| Q-09 | Severity/status vocabulary, recording profiles, retention, storage and event schema | DIAG |
| Q-10 | Simulator, model fidelity, actual test fixtures, hardware readiness and evidence owners | VER |
| Q-11 | Controller chaining mechanism, estimator placement and compute budgets on target hosts | ARC-008–009 |
| Q-12 | Build input pinning, ARM64 evidence and CI source analysis | [Constraints](system-constraints.md) |
