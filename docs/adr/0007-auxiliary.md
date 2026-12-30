# ADR-0007 — Functional auxiliary devices

Accepted on 2026-12-30 under the approved discovery baseline.

Sources include [SD-089](../system/discovery-register.md#sd-089) through [SD-096](../system/discovery-register.md#sd-096).

## Context

Profiles may carry multiple devices of one class.

## Options considered

Raw channels, generic commands or typed functional interfaces.

## Decision

Use named typed instances, individual policies and ros2_control by default.

## Consequences

Application code need not know physical addresses.

## Verification plan

Exercise two independent mock instances.
