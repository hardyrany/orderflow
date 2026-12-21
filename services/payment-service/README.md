# payment-service

OrderFlow Payment Service (Java 21 / Spring Boot).

## Responsibility

Owns payments. Consumes order.created (idempotent by eventId), processes
payments and publishes payment.processed / payment.failed. Validates JWT
issued by auth-service and enforces ownership.

## Ports

- Internal: 8084
- Database: payment_db (host 15435)

## API (/api/v1)

- GET  /payments
- GET  /payments/{id}
- GET  /payments/order/{orderId}
- POST /payments/{id}/refund (ADMIN)

## Events (Kafka)

- Consumes: order.created
- Publishes: payment.processed, payment.failed

## Run

./mvnw spring-boot:run -Dspring-boot.run.profiles=dev

## Tests

./mvnw test -Dspring.profiles.active=test

## Docker

docker build -t orderflow/payment-service .
