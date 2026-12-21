# api-gateway

OrderFlow API Gateway (Java 21 / Spring Boot / Spring Cloud Gateway).

## Ports

- Internal: 8080
- Host (dev): 18080

## Routes

- /api/v1/auth/** → auth-service (8086)
- /api/v1/customers/** → customer-service (8081)
- /api/v1/products/** → product-service (8082)
- /api/v1/orders/** → order-service (8083)
- /api/v1/payments/** → payment-service (8084)
- /api/v1/notifications/** → notification-service (8085)
- /api/v1/ai/** → ai-service (8090)

## Run

./mvnw spring-boot:run -Dspring-boot.run.profiles=dev
