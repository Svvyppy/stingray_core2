# Sensor integration

Initial support covers IMU/AHRS, pressure and depth sensors, DVL and altimeters.
This is platform scope, not mandatory equipment for every vehicle.
A device may provide pressure or a derived depth. Record which conversions have
already occurred. Slant range alone does not establish vertical altitude.

Hardware-specific calibration belongs with the device or driver. The vehicle description
owns extrinsics. Core supports operational calibration with known provenance.
Preserve acquisition and reception semantics, including missing or unreliable device time.
A discrete validity indication accompanies quantitative uncertainty when available.

## Requirement links

- [SENS-001 — Measurement processing](../system/system-requirements.md#sens-001)
- [SENS-002 — Time provenance](../system/system-requirements.md#sens-002)
- [SENS-003 — Calibration and quality](../system/system-requirements.md#sens-003)
