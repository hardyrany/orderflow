# product-service

OrderFlow Product Service (Java 21 / Spring Boot).

## Responsibility

Owns the product catalog and stock. Validates JWT issued by auth-service.
Exposes stock-check consumed by order-service and publishes product.* events.

## Ports

- Internal: 8082
- Database: product_db (host 15433)

## API (/api/v1)

- POST   /products (ADMIN)
- GET    /products
- GET    /products/{id}
- PUT    /products/{id} (ADMIN)
- GET    /products/{id}/stock
- PATCH  /products/{id}/stock (ADMIN/service)

## Events (Kafka)

- Publishes: product.created, product.updated

## Run

./mvnw spring-boot:run -Dspring-boot.run.profiles=dev

## Tests

./mvnw test -Dspring.profiles.active=test

## Docker

docker build -t orderflow/product-service .
