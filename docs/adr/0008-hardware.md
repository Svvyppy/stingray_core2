# ADR-0008 — Hardware and firmware contracts

Accepted on 2026-12-30 under the approved discovery baseline.

Sources include [SD-097](../system/discovery-register.md#sd-097) through [SD-114](../system/discovery-register.md#sd-114).

## Context

MCUs and direct devices have separate timing and lifecycle constraints.

## Options considered

One monolithic plugin or components partitioned by hardware and functional boundaries.

## Decision

Separate adaptation, protocol and transport. Use versioned ICDs, capability checks and distinct reconnection and activation.

## Consequences

Firmware and host can evolve independently subject to contract checks.

## Verification plan

Compare conformance cases and simulate changed identity and link recovery.
