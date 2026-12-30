# Interface catalog

[Public contracts](public-interfaces.md) cover supported client interactions.
[Internal contracts](internal-interfaces.md) describe component handoffs.
[ICDs](icd/README.md) govern independently developed firmware.

For each contract specify producer, consumer, units, frame, ranges, timestamps, freshness,
errors, compatibility and verification. Use standard ROS types where semantics match.
Document gaps before introducing custom types. Never encode angles as Twist angular rates.

Start with standard ROS 2 QoS defaults. Record actual endpoint compatibility, clock and
latency assumptions, failure detection and recovery. Verify delay, loss and reconnection.
Review any exception. A ROS domain separates graphs and does not establish authorization.

## Requirement links

- [ARC-011 — ROS graph](../system/system-requirements.md#arc-011)
