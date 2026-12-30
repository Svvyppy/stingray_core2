# System constraints and implementation gaps

## Approved constraints

ROS 2 Jazzy and ros2_control underpin Core. Standard Linux on AMD64 and ARM64 is the
deployment target. Toolchain and dependency versions need reproducible resolutions.
Physical timing guarantees require target evidence. See [Constitution](../../.specify/memory/constitution.md).

## Repository consistency audit · 2026-12-30

These are source observations, not change requests or evidence of passing tests.

| ID | Finding | Implication |
|---|---|---|
| C-01 | [Root README](../../README.md) describes empty src | Use the two package manifests as inventory |
| C-02 | README and [contributor guide](../../CONTRIBUTING.md) mention LLVM or formatter 18, [image](../../docker/Dockerfile) uses 20 | Verify tool versions against the actual build |
| C-03 | [Earlier guide](../stingray_core2.md) mentions bench4 | No corresponding profile was found |
| C-04 | [Mock test](../../src/stingray_bringup/test/test_profiles.py) expects position, [mock macro](../../src/stingray_description/urdf/common/mock_thrusters.xacro) declares thrust only | Resolve the intended fixture contract before relying on this test |
| C-05 | README describes disabled device access, [Compose](../../compose.yaml) mounts /dev and adds device rules | Do not assume isolation or permission to operate hardware |
| C-06 | [CI](../../.github/workflows/ci.yml) has no explicit ARM64 job | Cross-architecture evidence is missing |
| C-07 | [Workspace checks](../../tools/workspace.sh) verify clang-tidy configuration | This does not demonstrate C++ source analysis |
| C-08 | Mutable image tags and unpinned apt packages | Reproduction of exact build inputs is unproven |
| C-09 | Mixed base_link and base_link_fur geometry | Audit transformations before adopting FRD |
| C-10 | Previous Constitution VIII required distributed Core | Resolved in v2.0.0 by [ADR-0001](../adr/0001-core-host.md) |
| C-11 | Early single-clock wording was ambiguous | Resolved by SD-169/170 in [timing](../architecture/timing-architecture.md) |

## Assumptions requiring validation

Existing fixture names can assist migration. They do not establish device identity,
validated geometry or an operational profile. Installed Eigen, Cyclone DDS and libmodbus
are environment observations. Neither a particular algorithm nor a wire protocol follows
from the dependency list.
