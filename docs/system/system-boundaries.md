# System boundaries

| Actor | Supplies | Receives or owns |
|---|---|---|
| Stingray or another client | One externally selected setpoint stream | Mission, navigation targets, trajectory shaping, source selection |
| Operator or authorized system | Separate safety and auxiliary requests | Status, acknowledgement and authorization results |
| External localization | Qualified position, attitude or motion estimates | Ownership of vision and specialized localization processing |
| Device or MCU | Measurements, limits, identity and faults | Contracted device commands and independent protections |
| Test harness or simulator | Controlled synthetic inputs | Observed responses and evidence |

Mission planning, obstacle avoidance, computer vision, detection and autonomous mission
behavior remain external. A relative move is resolved by the client into a target in a
declared frame. Core owns tracking and holding that target. It can reject invalid or
stale data independently of source selection. A remote client is optional for internal
loop execution. Loss of required commands still calls for the approved fault policy.

[Public contracts](../interfaces/public-interfaces.md) · [Firmware boundary](../interfaces/icd/README.md)

## Requirement links

- [SYS-002 — Command ownership](../system/system-requirements.md#sys-002)
