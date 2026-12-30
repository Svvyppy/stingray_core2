# Public interfaces

| Group | Direction relative to Core | Semantics |
|---|---|---|
| Motion | In | One selected stream, typed mode and reference |
| Auxiliary | In | Named instance and functional operation |
| Safety | In and out | Separate authorization, intervention, acknowledgement and recovery |
| Vehicle state | Out | Qualified estimates and time references |
| Diagnostics | Out | Aggregated health and identifiable events |
| Capabilities | Out | Supported, available and active functions |
| External navigation | In | Qualified localization or motion observations |

These are conceptual groups. Topic names, types, service semantics and delivery parameters
await feature review. Direct mock commands in the older guide are test fixtures only.

## Requirement links

- [SYS-003 — Public motion boundary](../system/system-requirements.md#sys-003)
