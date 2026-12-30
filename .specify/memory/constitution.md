# stingray_core2 Constitution

## Core Principles

### I. Separation of Responsibilities

stingray_core2 MUST own low-level control, stabilization, state estimation, hardware
abstraction, diagnostics and safety. External applications MUST own mission planning,
computer vision, object detection and autonomous behavior.

Control algorithms, control allocation, hardware interfaces and communication transports
MUST have separate responsibilities and independently testable boundaries. Motion control
MUST compute dynamic and hydrostatic compensation, including buoyancy. The allocator MUST
distribute requested forces and moments using geometry and actuator constraints and report
saturation. It MUST NOT repeat compensation, which would distort the requested effort.

### II. ROS 2 Native Architecture

The platform MUST use ROS 2 Jazzy and base hardware abstraction and control infrastructure
on ros2_control. Designs MUST follow applicable ROS Enhancement Proposals (REPs) and prefer
established ROS 2 packages and mechanisms. Authors MUST document why an existing solution
cannot meet the requirement before introducing a custom one.

Components MUST use standard interfaces when their semantics match. A custom interface MUST
identify the semantic gap. For example, orientation angles MUST NOT be encoded in the
angular velocity fields of a Twist message.

### III. Hardware Independence

Control algorithms MUST operate on defined state and command contracts without device or
protocol dependencies. Dedicated hardware components MUST map device data to these contracts.
Transport components MUST encapsulate embedded communication and protocol details.

The same generic logic MUST support multiple robot profiles. Geometry, physical parameters,
device mappings and controller settings MUST reside in robot descriptions and configuration.
Changing a profile within supported capabilities MUST NOT require algorithm changes.

### IV. Real-Time and Deterministic Execution

Each component MUST explicitly classify its timing requirements by execution path where
applicable. The classification MUST reflect the consequences of missing a deadline.

- **Hard real-time** — a missed deadline violates a mandatory system constraint.
- **Firm real-time** — a late result has no value, but some misses are tolerable.
- **Soft real-time** — a late result retains value with degraded service.
- **Non-real-time** — correctness and service quality require no deadline guarantee.

Each timing guarantee MUST trace to a measurable system requirement and evidence that
the target hardware, operating system and runtime can meet it under the stated conditions.
Designs MUST NOT infer hard real-time guarantees from ROS 2 or general-purpose Linux.
Observed latency alone cannot establish a worst-case bound.

Each periodic control path MUST define its period, execution deadline, timing measurement
points and response to a missed deadline. Every communication path MUST specify a timeout
and timeout behavior. Plans MUST define how to verify these bounds under representative
load and faults on the target configuration.

Real-time paths MUST exclude unbounded waits, uncontrolled logging and avoidable dynamic
allocation. Components MUST preallocate recurring buffers and isolate blocking transport
work from the control loop. Any remaining allocation MUST have a documented bound and
timing evidence so that a slow device cannot silently exhaust the control budget.

### V. Safety and Fault Tolerance

Each robot profile MUST define its safe states, entry conditions, permitted actuator
outputs and recovery criteria. Hazard analysis MUST cover hardware and software failures,
including communication loss, stale commands, invalid sensor data and actuator failures.
Each fault MUST have a detection rule, response, diagnostic indication and recovery policy.

For each hazard, the design MUST assign detection, enforcement, safe-state entry and
recovery responsibilities across host software, embedded firmware and physical hardware.
Safety-critical actuator protection MUST remain effective if ROS 2, Linux, network
connectivity or high-level applications become unavailable, separately or together.
Where hazard analysis requires them, embedded controllers MUST independently enforce
communication watchdogs, actuator limits and safe-state transitions. Verification MUST
demonstrate the required protection with the relevant upstream dependencies unavailable.

Safety behavior MUST be independently testable through controlled fault injection.
AI agents MUST obtain explicit human authorization covering the operation and equipment
before interacting with physical hardware, including during hardware-in-the-loop tests.
Approval of a design alone MUST NOT be treated as permission to operate equipment.

### VI. Interface-First Development

Before implementation, authors MUST define component responsibilities, producers,
consumers and interface contracts. Contracts MUST specify units, frames, sign conventions,
valid ranges, timing, freshness and error semantics where applicable. Public changes MUST
document compatibility and migration impact and undergo review before merge.

Architectural decisions MUST be recorded as Architecture Decision Records (ADRs) following
`docs/adr/README.md`. Superseding decisions MUST link to prior records to preserve rationale.

### VII. Testing and Verification

Every new functional requirement MUST specify a verification method and observable pass
criteria. Tests MUST derive expected results from the requirement independently of the
implementation. Hardware-independent components MUST be testable without physical devices.

Teams MUST prefer automated unit and integration tests and justify manual verification.
Plans MUST support software-in-the-loop and hardware-in-the-loop verification where
applicable and explain which behaviors require each environment. Mock results MUST be
identified as such so reviewers can distinguish them from physical validation.

### VIII. Centralized Core and Distributed Integration

All stingray_core2 runtime components MUST operate on a single onboard computer.
The platform MUST support integration with external applications executing on separate
computers through explicitly defined ROS 2 interfaces. Core control loops MUST NOT require
network communication with external applications for their internal execution.

Network-facing interfaces MUST define communication semantics, QoS compatibility, timing
assumptions, failure detection and recovery behavior. Deployment configuration MUST remain
separate from application logic.

### IX. Reproducible Development

Development and build procedures MUST be reproducible on AMD64 and ARM64. Packages MUST
declare dependencies in `package.xml`. Shared tooling and system dependencies MUST be
captured in the versioned development environment used by CI. Changes affecting platform
support MUST include verification evidence for both architectures.

Build tools, direct and transitive dependencies and container images MUST use controlled,
traceable versions. Build inputs MUST identify the exact versions or artifacts needed to
reproduce a revision. Mutable references MUST be constrained by immutable resolutions
or equivalent controls so that rebuilding cannot silently select different inputs.
Dependency updates MUST be deliberate, expose the changed resolutions for review and
include verification against the affected builds and tests.

Automated CI/CD gates MUST enforce applicable build, formatting, static analysis and test
checks before merge. Reviewers MUST distinguish tool configuration validation from analysis
of changed code. Hardware-free checks MUST remain runnable without access to a robot.

### X. Specification-Driven Development

Authors MUST select a workflow proportional to complexity and risk. New functionality,
public behavior or interface changes, architectural changes and safety-critical changes
MUST follow the full applicable workflow, including an approved specification and a
compliant plan before implementation, followed by verification and review.

Low-risk documentation fixes, formatting changes and behavior-preserving maintenance
MAY use a lightweight workflow that records scope, risk and verification in the review
without a separate feature specification or plan. Full workflow triggers take precedence.
All workflows retain applicable review, approval and merge gates. Bug fixes MUST include
regression verification where applicable or document why it does not apply.

Requirements MUST have stable identifiers, unambiguous acceptance criteria and traceability through plans to verification.

AI agents MUST NOT invent missing engineering requirements. Authors MUST mark unresolved
items with `NEEDS CLARIFICATION`, describe the affected decision and obtain clarification
before dependent work proceeds. Architectural changes and safety-critical decisions MUST
receive explicit human approval before implementation.

### XI. Simplicity and Maintainability

Authors MUST prefer the simplest maintainable design that meets the verified requirements.
They MUST assess existing functionality before adding dependencies or duplicating code.
Every new abstraction MUST identify a demonstrated problem and explain why a simpler
solution is insufficient. Speculative future reuse alone is insufficient justification.

## Engineering Evidence

A feature plan MUST link requirements to the affected contracts, profiles, verification
methods and expected results. Where timing or safety is affected, the plan MUST identify
the source of each limit and the tests for boundary and failure conditions. Example
settings and mock configurations MUST NOT establish operational limits.

Verification records MUST identify the revision, environment, configuration, results and
limitations. Bench changes MUST also document firmware version and rollback procedure
as described in `CONTRIBUTING.md`.

## Review Gates

Every implementation plan MUST include a Constitution Check before implementation and
repeat it after design changes. Every code review MUST record its own compliance check.
Both checks MUST identify applicable principles, link evidence, explain exclusions and
list unresolved violations or approved exceptions.

Before merge, reviewers MUST check the results of `bash tools/workspace.sh check` and
any additional applicable checks, confirm required approvals and verify traceability.
Unresolved violations without an approved exception MUST block merge.

## Definition of Done

A feature MUST meet all of the following conditions before it can be marked complete.

- The implementation covers all approved requirements.
- Verification confirms that all acceptance criteria are satisfied.
- All applicable automated checks pass.
- Required verification evidence is available to reviewers.
- Documentation and interface contracts reflect the delivered behavior.
- Each requirement remains traceable to its implementation and verification results.
- Outstanding limitations and risks are documented.
- All required human approvals are recorded.

## Governance

This constitution takes precedence over implementation plans and feature-level decisions.
An amendment MUST describe its rationale, affected principles, compatibility impact and
migration steps. Explicit human approval MUST be recorded before adoption. On adoption,
record the ratification date for the first version and preserve it in later revisions.
Update the amendment date and version with each approved change.

Semantic versioning applies. Increment MAJOR for incompatible changes, including principle
removal or redefinition, MINOR for new principles or materially expanded guidance, and
PATCH for clarifications that leave obligations unchanged.

Exceptions MUST document the affected rule, scope, justification, risks, mitigations and
review or expiry condition. A human reviewer MUST explicitly approve the exception and
link the decision from the plan and code review. Exceptions apply only to the recorded
scope and cannot substitute for authorization to operate physical hardware.

**Version**: 2.0.0 | **Ratified**: 2026-12-30 | **Last Amended**: 2026-12-30
