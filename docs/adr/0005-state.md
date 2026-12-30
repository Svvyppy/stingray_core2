# ADR-0005 — Qualified navigation estimates

Accepted on 2026-12-30 under the approved discovery baseline.

Sources include [SD-055](../system/discovery-register.md#sd-055) through [SD-073](../system/discovery-register.md#sd-073).

## Context

Some devices report raw observations, others supply estimates.

## Options considered

Device-only, internal estimation only, or modular integration.

## Decision

Allow single-source, redundant and fused estimates with source time and quality. Accept external localization.

## Consequences

Availability and uncertainty must be visible to consumers.

## Verification plan

Replay missing, delayed and simultaneous inputs and inspect validity.
