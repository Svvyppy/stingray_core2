# ADR-0013 — Simulation and verification boundaries

Accepted on 2026-12-30 under the approved discovery baseline.

Sources include [SD-194](../system/discovery-register.md#sd-194) through [SD-216](../system/discovery-register.md#sd-216).

## Context

Mock interfaces cannot establish physical performance.

## Options considered

Mock-only testing, embedded simulation dependencies or layered environments.

## Decision

Use layered tests and external physics integration with shared contracts and explicit evidence limits.

## Consequences

Simulator selection remains a future decision. Keep runtime dependencies independent.

## Verification plan

Audit environment labels, reproducibility, CI coverage and links to requirements.
