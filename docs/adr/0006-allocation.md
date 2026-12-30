# ADR-0006 — Normalized thrust allocation

Accepted on 2026-12-30 under the approved discovery baseline.

Sources include [SD-074](../system/discovery-register.md#sd-074) through [SD-088](../system/discovery-register.md#sd-088).

## Context

The hardware and controller need a stable boundary.

## Options considered

Physical thrust output, normalized physical thrust or direct motor drive. Priority or proportional saturation.

## Decision

Support generated and explicit matrix models. Normalize against nominal thrust and use proportional scaling. Return saturation only. Hand confirmed failures to safety.

## Consequences

Hardware owns drive characteristics. Unsupported directions require further definition.

## Verification plan

Test equivalent matrices, derating and the confirmed-failure handoff in simulation.
