# Working on stingray_core2

Read the [constitution](.specify/memory/constitution.md) first. Use the
[engineering handbook](docs/README.md) to find relevant subsystem contracts and ADRs.
Project documents are in English. Use Russian for interactive engineering discussion.

## Spec Kit workflow

1. For a feature, find the affected [requirements](docs/system/system-requirements.md),
   [interfaces](docs/interfaces/README.md) and [hazards](docs/safety/hazard-log.md).
   Carry their stable IDs into the specification. Distinguish current implementation
   from target behavior and identify affected profiles and operating modes.
2. Check [open decisions](docs/system/open-questions.md). Mark unresolved inputs
   NEEDS CLARIFICATION. Never infer limits, algorithms or wire formats from examples.
   Seek clarification before dependent implementation.
3. Follow the proportional workflow in Constitution X. For full workflow changes obtain
   specification approval, include the Constitution Check in the plan and repeat it
   after design changes. Record architectural decisions under docs/adr. Architectural
   and safety-critical decisions need explicit human approval.
4. Link tasks and acceptance cases to the [verification matrix](docs/verification/requirements-traceability.md).
   Record actual results, unverified assumptions and limits. Use the repository checks
   in [CONTRIBUTING](CONTRIBUTING.md) as applicable, including `bash tools/workspace.sh check`.
   Do not present mock results as physical evidence. Check compliance during review.

## Boundaries

Core runs on one Linux host. External applications own command arbitration and missions.
Motion control owns compensation. Allocation requests normalized physical thrust.
Hardware owns device conversion. Read [frame conventions](docs/architecture/coordinate-conventions.md)
before touching geometry. Existing mock channels do not define a public API.

Physical hardware operations require explicit human authorization covering the operation
and equipment. Design approval alone is insufficient. Preserve unrelated workspace edits.
