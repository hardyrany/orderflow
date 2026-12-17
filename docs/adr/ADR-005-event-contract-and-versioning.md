# ADR-005 — Event Contract and Versioning

## Status

Accepted

## Context

Kafka events are shared contracts between producer and consumer services.
They must be consistent, versioned and safe to evolve without breaking
consumers.

## Decision

All domain events follow a common envelope:

```json
{
  "eventId": "uuid",
  "eventType": "OrderCreated",
  "occurredAt": "timestamp",
  "producer": "order-service",
  "version": 1,
  "payload": {}
}
```

Rules:

- `eventId` is mandatory and unique.
- Events are versioned via the `version` field.
- Consumers are idempotent and deduplicate by `eventId`.
- Retry and failure handling are defined per consumer.
- DLQ is used when applicable.
- Breaking changes require a new event version or a new event type.

## Consequences

### Positive

- Consistent, predictable event structure.
- Safe evolution without breaking consumers.
- Idempotency and traceability supported by the envelope.

### Negative / Trade-offs

- Producers and consumers must agree on the envelope.
- Payload changes still require coordination.
