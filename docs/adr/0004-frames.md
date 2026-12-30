# ADR-0004 — Body and navigation frames

Accepted on 2026-12-30 under the approved discovery baseline.

Sources include [SD-039](../system/discovery-register.md#sd-039) through [SD-054](../system/discovery-register.md#sd-054).

## Context

Existing vehicle descriptions use different structural frames.

## Options considered

FLU/ENU only, or FRD/NED with explicit ROS conversions. Mass center or structural origin.

## Decision

Use FRD/NED engineering conventions, SI and a fixed structural reference. Preserve explicit ROS transforms and heading metadata.

## Consequences

The FUR geometry needs an audit. Payload changes need no redefinition of the origin.

## Verification plan

Check basis vectors, signs and moment references against known geometry.
