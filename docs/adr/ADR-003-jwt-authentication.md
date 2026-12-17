
# ADR-003 — JWT Authentication

## Status

Accepted

## Context

OrderFlow exposes APIs through the `api-gateway` and several services.
Authentication and authorization must be consistent across services without
sharing sessions or a centralized session store.

## Decision

Use stateless JWT authentication.

- `customer-service` is the only service that issues tokens.
- Login flow: credentials → BCrypt verification → JWT issued.
- JWT claims:
  - `sub` = customerId
  - `roles` = [...]
  - `iss` = `orderflow`
  - `iat`
  - `exp`
- All other services validate the JWT (OAuth2 Resource Server).
- The `api-gateway` validates the JWT before routing.
- RBAC (`@PreAuthorize`) and ownership are verified separately.
- Tokens are signed with a shared secret provided via environment variables
  (never committed to Git).

## Consequences

### Positive

- Stateless authentication, no session store.
- Consistent validation across services.
- Easy horizontal scaling.

### Negative / Trade-offs

- Token revocation is not immediate (valid until `exp`).
- Shared signing secret must be managed securely.
- Clock skew and key rotation must be considered.
