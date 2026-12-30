# Simulation strategy

| Environment | What it can check | Evidence limitation |
|---|---|---|
| Mock hardware | Profile structure, names, lifecycle | No physical response |
| SIL | Behavior against a specified model | Limited by model validity |
| Device emulator | ICD exchange and faults | No actual firmware behavior |
| HIL | Hardware and software interaction | Limited to tested rig |
| Bench or vehicle | Observed behavior in stated conditions | No extrapolation beyond reviewed scope |

Keep physics external. Reuse applicable vehicle parameters with unit and frame provenance.
Select environments through configuration. Record revisions, initial conditions, input
sequence, time source and expected observations so a scenario can be repeated.
Only mock support is visible in the reviewed packages. Simulator selection remains open.

## Requirement links

- [VER-003 — Test levels](../system/system-requirements.md#ver-003)
- [VER-004 — Simulation parity](../system/system-requirements.md#ver-004)
- [VER-005 — Simulator boundary](../system/system-requirements.md#ver-005)
