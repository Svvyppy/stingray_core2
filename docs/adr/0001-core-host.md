# ADR-0001 — Centralized Core and distributed clients

Accepted on 2026-12-30 under the approved discovery baseline.

Sources include [SD-152](../system/discovery-register.md#sd-152) through [SD-160](../system/discovery-register.md#sd-160) and [SD-167](../system/discovery-register.md#sd-167) through [SD-168](../system/discovery-register.md#sd-168).

## Context

The control cycle needs explicit placement and client independence.

## Options considered

Distributed Core, mandatory single host for all applications, or centralized Core with remote clients.

## Decision

Run all Core components on one standard Linux onboard host. Share one Controller Manager cycle for motion and allocation. Keep remote applications external.

## Consequences

Constitution VIII changed incompatibly from v1.0.0 to v2.0.0. The original ratification date remains 2026-12-30. Review older plans and combined host load. This record supersedes the earlier distributed Core assumption.

## Verification plan

Inspect runtime placement, controller order and client loss behavior.
