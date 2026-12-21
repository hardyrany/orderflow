# auth-service

OrderFlow Auth Service (Java 21 / Spring Boot).

## Responsibility

Authentication and authorization. Issues JWTs, manages refresh tokens and
revocation via Redis, enforces RBAC.

## Ports

- Internal: 8086
- Database: auth_db (host 15437)
- Redis: 16379

## API (/api/v1)

- POST /auth/register
- POST /auth/login
- POST /auth/refresh
- POST /auth/logout
- GET  /auth/me
- POST /auth/change-password

## Events (Kafka)

- Publishes: auth.user.registered, auth.login.succeeded, auth.login.failed

## Run

./mvnw spring-boot:run -Dspring-boot.run.profiles=dev

## Tests

./mvnw test -Dspring.profiles.active=test

## Docker

docker build -t orderflow/auth-service .
