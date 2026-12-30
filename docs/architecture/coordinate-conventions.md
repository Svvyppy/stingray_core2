# Frames and physical conventions

| Quantity | Approved convention |
|---|---|
| Body | Right-handed FRD, x forward, y right, z down |
| Positive rotation | Roll lowers starboard, pitch raises bow, yaw turns right |
| Navigation | Geographic NED, x north, y east, z down |
| Heading | Identify true, magnetic or configured local reference |
| Origins | Local initialization or external reference. Arbitrary local x is not geographic north |
| Vertical | Depth positive downward from surface, altitude positive upward from seabed |
| Attitude | Individual RPY targets, quaternion full estimates and tf2, algorithm-specific internals |
| Units | SI including rad, m, s, N and N·m. Normalized requests are dimensionless |

The body origin is fixed to the structure. Store mass and buoyancy centers separately.
A changed origin requires moment transfer as well as rotation. At coincident origins,
FRD vector (x,y,z) becomes FLU (x,−y,−z). Geographic NED becomes ENU (y,x,−z).
These vector mappings do not specify an Euler sequence or a transformation for all data types.
Use tf2 with explicit value, timestamp and covariance semantics.

## Migration risk

[Current Xacro](../../src/stingray_description/urdf/common/vehicle.xacro) rotates the optional
base_link_fur through a quarter turn about x. With an FLU parent this yields forward-up-right.
NeoWelt disables that link. Renaming it FRD would change the physical interpretation.
Audit poses, meshes, thrust directions and sensor extrinsics separately.
ROS-facing FLU/ENU and explicit FRD/NED companions remain a proposal for the exact TF tree.

## Requirement links

- [ARC-005 — Frames and origin](../system/system-requirements.md#arc-005)
- [ARC-006 — Vertical and attitude conventions](../system/system-requirements.md#arc-006)
- [ARC-007 — Reference semantics](../system/system-requirements.md#arc-007)
- [SYS-004 — Units](../system/system-requirements.md#sys-004)
