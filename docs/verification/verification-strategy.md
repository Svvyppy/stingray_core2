# Verification strategy

Select review, analysis, automated tests, SIL, HIL, bench or vehicle validation according
to risk and observability. Compare independent expectations to externally observable
results. Include local fault injection and cross-subsystem scenarios. Verify ICD cases
on each applicable implementation. Preserve the differences between test environments.

## Evidence record

Capture verification ID, requirement and hazard links, scenario, expected and actual
outcome, software and firmware revisions, profile, environment, verdict, artifact link,
limitations and review status. Keep experiment recordings outside Git per
[CONTRIBUTING](../../CONTRIBUTING.md). Use [traceability](requirements-traceability.md)
to find planned checks. No execution is asserted.

## Readiness

Apply the constitutional Definition of Done to features. Record integration readiness,
hardware test readiness and human operational approval separately. Missing required
evidence remains a gap. Software completion cannot establish physical readiness.

## Requirement links

- [VER-001 — Safety verification](../system/system-requirements.md#ver-001)
- [VER-002 — Readiness and evidence](../system/system-requirements.md#ver-002)
- [VER-006 — Test coverage](../system/system-requirements.md#ver-006)
- [VER-007 — Regression and CI](../system/system-requirements.md#ver-007)
