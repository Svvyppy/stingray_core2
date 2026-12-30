# ADR-0002 — Platform and command ownership

Accepted on 2026-12-30 under the approved discovery baseline.

Sources include [SD-001](../system/discovery-register.md#sd-001) through [SD-026](../system/discovery-register.md#sd-026).

## Context

Multiple vehicle families need a reusable API.

## Options considered

Stingray-only integration or a reusable client boundary with internal or external arbitration.

## Decision

Keep arbitration, missions and perception external. Expose operational modes and typed capabilities for configurable profiles.

## Consequences

A client resolves relative targets. Profile support and runtime availability can differ.

## Verification plan

Exercise a substitute client on partial and full actuation fixtures.
