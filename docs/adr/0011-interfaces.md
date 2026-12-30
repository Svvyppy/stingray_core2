# ADR-0011 — ROS integration boundaries

Accepted on 2026-12-30 under the approved discovery baseline.

Sources include [SD-171](../system/discovery-register.md#sd-171) through [SD-173](../system/discovery-register.md#sd-173).

## Context

Remote clients need predictable contracts.

## Options considered

All endpoints public or separate public and internal interfaces. Shared or separate domains.

## Decision

Separate API and internals, use one domain per vehicle and standard QoS defaults initially.

## Consequences

Default compatibility requires endpoint-level review.

## Verification plan

Inspect endpoint classifications and test remote integration and domain separation.
