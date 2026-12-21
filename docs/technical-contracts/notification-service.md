# Technical Contract — notification-service

## Responsibility

Owns notifications. Consumes payment.processed and notification.generated
from Kafka (idempotent by eventId), persists notifications and exposes
read endpoints. Validates JWT issued by auth-service. Enforces ownership.
Does NOT issue JWT or manage credentials/Redis.

## Bounded Context

- Notification delivery (simulated log/email)
- Notification history
- Notification events

## Domain Scope (initial)

- Notification: id (UUID), orderId, customerId, type, channel, message,
  status, createdAt, updatedAt
- NotificationStatus: PENDING, SENT, FAILED

## API Scope (/api/v1)

- GET /notifications                  — list (ownership: customer sees own)
- GET /notifications/{id}             — detail (ownership)
- GET /notifications/order/{orderId}  — notifications by order (ownership)

## Persistence

- Database: notification_db (PostgreSQL, host port 15436)
- Flyway migrations
- Tables: notifications, processed_events (idempotency by eventId)

## Messaging

Consumes (Kafka, envelope ADR-005, idempotent by eventId):

- payment.processed
- notification.generated
Publishes (Kafka, envelope ADR-005):
- notification.sent

## Security

- Validates JWT issued by auth-service (OAuth2 Resource Server)
- RBAC via @PreAuthorize
- Ownership validated separately (customer only sees own notifications)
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
- Tests: Boot 4 test starters, Testcontainers (core, PostgreSQL, Kafka,
  JUnit Jupiter)
- Build: OWASP Dependency-Check (+ suppression file)
- Note: JJWT not required

## Ports and Profiles

- Internal port 8085
- Profiles: application.yml, application-dev.yml, application-test.yml,
  application-docker.yml

## Definition of Ready

[x] responsibility and bounded context
[x] initial domain and data model
[x] endpoints (/api/v1)
[x] Flyway migrations planned
[x] dependencies and compatible versions
[x] port and database (notification_db)
[x] communication (Kafka consume payment.processed / notification.generated + publish notification.sent)
[x] security (JWT validation, RBAC, ownership)
[x] observability
[x] Docker baseline
[x] test strategy
