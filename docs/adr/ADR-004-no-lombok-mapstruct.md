# ADR-004 — No Lombok, No MapStruct

## Status

Accepted

## Context

Lombok and MapStruct are common in Spring Boot projects, but they add
compile-time magic and tooling dependencies. OrderFlow aims for explicit,
readable code that is easy to explain and review.

## Decision

Do not use Lombok or MapStruct in any service.

- Constructors, getters and setters are written explicitly when needed.
- Entity ↔ DTO mapping is done manually in dedicated mapper classes.
- DTOs are Java records where appropriate.

## Consequences

### Positive

- No annotation processor magic; code is explicit and debuggable.
- No IDE/compiler compatibility issues.
- Easier to explain in interviews and code reviews.

### Negative / Trade-offs

- More boilerplate code.
- Manual mappers must be kept in sync with entities and DTOs.
