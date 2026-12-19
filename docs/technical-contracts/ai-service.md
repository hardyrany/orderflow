# Technical Contract — ai-service

## Responsibility

Serviço Python/FastAPI de inteligência transversal do OrderFlow: consome eventos
de todos os serviços, calcula risco (scikit-learn), gera texto (LLM) e responde
a consultas (RAG). Não acede a BDs de outros serviços.

## Bounded Context

- Inferência e geração de texto
- Vector store próprio (ai_db + pgvector)
- Cache/persistência de respostas LLM

## Domain Scope (initial)

- Prediction (orderId, riskScore, riskLevel)
- GeneratedNotification (orderId, customerId, message)
- SecurityAlert (eventType, severity, reason)
- LlmCache (promptHash, prompt, response, model, createdAt, lastUsedAt)
- Embeddings (pgvector) para RAG

## API Scope (/api/v1)

- POST /predict
- POST /generate
- POST /chat
- GET /health
- GET /metrics

## Persistence

- ai_db (PostgreSQL + pgvector, host port 15438)
- Tabelas: predictions, generated_notifications, security_alerts,
  llm_cache, embeddings (vector)
- Extensão vector criada no arranque

## Cache & Persistence (Redis + ai_db)

Fluxo cache-aside com persistência durável:

1. Pedido → verifica Redis (`ai:llm:<hash>`).
   - Hit → devolve resposta.
   - Miss → chama LLM.
2. Após LLM:
   - guarda no Redis com TTL (ex.: 24h);
   - persiste em ai_db (llm_cache) em background (BackgroundTasks).
3. Se Redis perder a chave:
   - consulta ai_db por prompt_hash;
   - se existir → recarrega no Redis com novo TTL e devolve;
   - se não existir → chama LLM e repete.
Redis também usado para:

- idempotência Kafka (`ai:event:<eventId>`, TTL)
- cache de features (`ai:features:<key>`)
- rate limiting (`ai:rate:<client>`)
- estado de sessão do chat (`ai:chat:<session>`)
Namespaces: `ai:*` (partilhado com `auth:*`).

## Messaging

Consome (Kafka, idempotente por eventId):

- auth.user.registered, auth.login.succeeded, auth.login.failed
- customer.created, customer.updated
- product.created, product.updated
- order.created, order.cancelled
- payment.processed, payment.failed
- notification.sent
Publica:
- prediction.created
- notification.generated
- security.alert

## Security

- Valida JWT emitido pelo auth-service quando exposto via gateway.
- Segredos por env var (OPENAI_API_KEY, etc.).

## Observability

- /health, /metrics (prometheus_client)
- logs estruturados com correlation ID

## Maven/Python Dependencies

- fastapi, uvicorn, pydantic, pydantic-settings
- confluent-kafka
- scikit-learn, joblib
- psycopg[binary], pgvector
- langchain, langchain-openai, langchain-postgres
- redis
- prometheus-client, httpx
- pytest, pytest-asyncio

## Ports and Profiles

- Internal port 8090
- Env: KAFKA_BOOTSTRAP_SERVERS, AI_DB_URL, REDIS_URL, LLM_PROVIDER,
  OLLAMA_URL, OPENAI_API_KEY

## Definition of Ready

[x] responsibility and bounded context
[x] initial domain and data model
[x] endpoints (/api/v1)
[x] migrations/init (pgvector)
[x] dependencies and versions
[x] port and database (ai_db)
[x] communication (Kafka transversal + HTTP)
[x] security (JWT validation when exposed)
[x] observability
[x] Docker baseline
[x] test strategy
