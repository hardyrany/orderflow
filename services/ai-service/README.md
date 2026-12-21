# ai-service

OrderFlow AI Service (Python 3.12 / FastAPI).

## Responsibility

Cross-cutting AI bounded context. Consumes events from all services
(idempotent by eventId), runs ML inference (scikit-learn) and generates
text (LLM). Publishes prediction.created, notification.generated and
security.alert. Owns ai_db (PostgreSQL + pgvector) and uses Redis for
LLM cache, idempotency and rate limiting.

## Ports

- Internal: 8090
- Database: ai_db (host 15438, pgvector)
- Redis: 16379 (namespace ai:*)

## API (/api/v1)

- POST /predict
- POST /generate
- POST /chat
- GET  /health
- GET  /metrics

## Events (Kafka)

- Consumes: auth.*, customer.*, product.*, order.*, payment.*, notification.sent
- Publishes: prediction.created, notification.generated, security.alert

## Run locally

```bash
python -m venv .venv
source .venv/Scripts/activate
pip install -e ".[dev]"
pytest
uvicorn app.main:app --port 8090
