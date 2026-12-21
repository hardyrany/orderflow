# notification-service

OrderFlow Notification Service (Java 21 / Spring Boot).

## Responsibility

Owns notifications. Consumes payment.processed and notification.generated
(idempotent by eventId), persists notifications and exposes read endpoints.
Validates JWT issued by auth-service and enforces ownership.

## Ports

- Internal: 8085
- Database: notification_db (host 15436)

## API (/api/v1)

- GET /notifications
- GET /notifications/{id}
- GET /notifications/order/{orderId}

## Events (Kafka)

- Consumes: payment.processed, notification.generated
- Publishes: notification.sent

## Run

./mvnw spring-boot:run -Dspring-boot.run.profiles=dev

## Tests

./mvnw test -Dspring.profiles.active=test

## Docker

docker build -t orderflow/notification-service .
