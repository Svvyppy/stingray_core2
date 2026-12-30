# ADR-0003 — Motion modes and compensation

Accepted on 2026-12-30 under the approved discovery baseline.

Sources include [SD-027](../system/discovery-register.md#sd-027) through [SD-038](../system/discovery-register.md#sd-038).

## Context

Normalized demand and measured speed have different semantics.

## Options considered

Physical speed regulation, normalized requests or both.

## Decision

Use normalized open-loop axes and regulated targets according to approved modes. Motion control owns compensation and passes a physical wrench.

## Consequences

No separate public velocity regulator is required. Allocation is mode-independent.

## Verification plan

Trace normalized channels and compensation status for each approved mode.
