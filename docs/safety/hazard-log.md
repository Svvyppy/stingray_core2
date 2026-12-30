# System hazard log

**Preliminary review only.** These candidate scenarios support discovery. No risk rating,
mitigation effectiveness, residual risk acceptance or operational release is implied.

| Candidate | Potential harm and initiating condition | Review links | Allocation to review |
|---|---|---|---|
| HAZ-001 | Unexpected motion after reconnect or stale command | F-01, F-02, SAFE-001 | Host authorization and firmware protections |
| HAZ-002 | Collision following invalid depth or position feedback | F-03, F-04, SENS-003, SAFE-007 | Estimation, control and safety |
| HAZ-003 | Loss of control after thruster failure | F-05, ALLOC-004, SAFE-008 | Device, allocation and safety |
| HAZ-004 | Uncontrolled actuator output after loss of host protection | F-09, F-13, SAFE-003 | Host, firmware and independent hardware |
| HAZ-005 | Unintended device action after identity mismatch | F-11, HW-004, SAFE-009 | Integration and pre-activation checks |

All entries are proposed and open. For each, profile and context, detailed causes,
harm assessment, approved controls, accountable owner, feature links, test results
and human disposition remain **NEEDS CLARIFICATION**. Links above identify requirements
to examine, not proof of mitigation. Use the [verification matrix](../verification/requirements-traceability.md).

## Requirement links

- [SAFE-006 — Hazard traceability](../system/system-requirements.md#safe-006)
