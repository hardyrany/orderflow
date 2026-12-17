# ADR-002 — Kafka Events

## Status

Accepted

## Context

Some OrderFlow flows are asynchronous and must decouple services:
`order-service` publishes `order.created`, `payment-service` consumes it and
publishes `payment.processed`, and `notification-service` consumes
`payment.processed`. HTTP is reserved for synchronous operations that require
an immediate response.

## Decision

Use Apache Kafka as the event backbone.

- Kafka runs as a single broker in Docker Compose for local/dev.
- Events are published to topics named after the event type:
  - `order.created`
  - `payment.processed`
- Events follow the contract defined in ADR-005 (eventId, eventType,
  occurredAt, producer, version, payload).
- Consumers are idempotent and deduplicate by `eventId`.
- Retry, failure handling and DLQ are introduced when resilience work starts
  (see ADR-006 for the Outbox timing).

## Consequences

### Positive

- Decoupling between order, payment and notification.
- Asynchronous processing and eventual consistency.
- Scalable event-driven flows.

### Negative / Trade-offs

- Operational overhead of running and monitoring Kafka.
- Eventual consistency and duplicate delivery must be handled.
- Requires idempotent consumers and a reliable publishing strategy (Outbox).
