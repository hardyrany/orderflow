# ADR-006 — Outbox Introduction Timing

## Status

Accepted

## Context

The architecture principle requires Transactional Outbox for reliable event
publishing. However, the workflow states that resilience mechanisms should be
introduced only after the functional flow exists.

## Decision

The first version of `order-service` publishes `order.created` directly after
the local transaction commits. This is recorded as technical debt in the
`order-create` Slice Doc.

The `order-outbox` slice (Phase 15) replaces direct publishing with the
Transactional Outbox pattern.

## Consequences

### Positive

- Functional order flow delivered earlier.
- No premature complexity before the flow is proven.

### Negative / Trade-offs

- Possible event loss if publishing fails after commit.
- Technical debt explicitly tracked and scheduled for Phase 15.
