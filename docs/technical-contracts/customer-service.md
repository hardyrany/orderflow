# Technical Contract — customer-service

## Responsibility

Owns customer profile and personal data. Validates JWT issued by auth-service.
Manages customer ownership and publishes customer.* events. Does NOT issue JWT
or manage credentials/Redis.

## Bounded Context

- Customer profile (personal data)
- Ownership checks
- Customer events

## Domain Scope (initial)

- Customer: id (UUID), email, fullName, phone, createdAt, updatedAt
- Roles are owned by auth-service

## API Scope (/api/v1)

- GET /customers/me — current customer profile (JWT required)
- PUT /customers/me — update profile (ownership)
- GET /customers/{id} — ADMIN only
- DELETE /customers/me — optional

## Persistence

- Database: customer_db (PostgreSQL, host port 15432)
- Flyway migrations
- Tables: customers

## Messaging

Publishes (Kafka, envelope ADR-005):

- customer.created
- customer.updated
Kafka dependencies kept in the baseline POM.

## Security

- Validates JWT issued by auth-service (OAuth2 Resource Server)
- RBAC via @PreAuthorize
- Ownership validated separately (customer can only access own data)
- JWT secret via environment variable

## Observability

- Spring Boot Actuator
- health, metrics
- Micrometer Prometheus endpoint

## Maven Dependencies

- Spring Boot Web MVC, Validation, Actuator, DevTools, Dotenv
- SpringDoc OpenAPI 3.2.1
- Data JPA + PostgreSQL driver
- Flyway + Flyway PostgreSQL
- Spring Security
- OAuth2 Resource Server
- Kafka
- Micrometer Prometheus
- Tests: Boot 4 test starters, Testcontainers (core, PostgreSQL, Kafka, JUnit Jupiter)
- Build: OWASP Dependency-Check (+ suppression file)
- Note: JJWT not required (token validation delegated to auth-service)

## Ports and Profiles

- Internal port 8081
- Profiles: application.yml, application-dev.yml, application-test.yml,
  application-docker.yml

## Definition of Ready

[x] responsibility and bounded context
[x] initial domain and data model
[x] endpoints (/api/v1)
[x] Flyway migrations planned
[x] dependencies and compatible versions
[x] port and database (customer_db)
[x] communication (HTTP + Kafka customer.*)
[x] security (JWT validation, RBAC, ownership)
[x] observability
[x] Docker baseline
[x] test strategy
