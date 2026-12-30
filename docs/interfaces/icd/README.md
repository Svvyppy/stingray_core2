# Interface control documents

No device ICD or wire protocol is approved here. Use this review outline when preparing
a device-specific contract. Core and firmware are developed independently.

1. Identify device class, contract revision, owners, expected capabilities and compatibility.
2. Describe responsibilities, lifecycle, initialization, activation and recovery.
3. Define communication model, encoding, commands, telemetry, units, ranges and frames.
4. Specify time source, deadlines, age limits, communication timeouts and exception handling.
5. Link hazards to host, firmware and independent hardware responsibilities.
6. Define common conformance cases, expected outcomes and evidence for each implementation.
7. Record revision history and migration impact separately from firmware version.

Installed transport libraries and STM32 references in legacy notes do not select a protocol.

## Requirement links

- [ICD-001 — Firmware boundary](../../system/system-requirements.md#icd-001)
- [ICD-002 — Contract coverage](../../system/system-requirements.md#icd-002)
