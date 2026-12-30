# State estimation

Select sources and strategy by variable and vehicle. Device estimates can pass through,
redundant sources can be selected under a reviewed switching policy, and fusion can
combine qualified observations. External localization supplies estimates. Vision and
object detection stay external.

Position, attitude, ground and water velocities, angular rates, depth and altitude are
candidate state fields according to capability needs. Preserve frame, measurement time,
availability and quality. Unknown values do not equal zero. Exact schemas, fusion
algorithms, dependency models and switching rules remain open.

## Requirement links

- [EST-001 — Velocity references](../system/system-requirements.md#est-001)
- [EST-002 — Velocity use](../system/system-requirements.md#est-002)
- [EST-003 — Modular estimator](../system/system-requirements.md#est-003)
- [EST-004 — Input strategies](../system/system-requirements.md#est-004)
