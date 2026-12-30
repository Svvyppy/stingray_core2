# ADR-0012 — Health and recorded evidence

Accepted on 2026-12-30 under the approved discovery baseline.

Sources include [SD-174](../system/discovery-register.md#sd-174) through [SD-193](../system/discovery-register.md#sd-193).

## Context

Safety decisions and engineering observation need common facts.

## Options considered

Independent reports only, central detection or local reporting with aggregation.

## Decision

Aggregate local ROS diagnostics while safety consumes sources independently. Separate events, logs and rosbag2 recordings.

## Consequences

Recorded profiles need revision context and storage policies.

## Verification plan

Compare local and aggregate events and review a replay fixture.
