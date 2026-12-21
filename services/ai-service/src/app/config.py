from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    kafka_bootstrap_servers: str = "172.25.5.67:9092"
    ai_db_url: str = "postgresql://admin:admin123@172.25.5.67:5433/ai_db"
    redis_url: str = "redis://172.25.5.67:6379/0"
    llm_provider: str = "ollama"
    ollama_url: str = "http://172.25.5.67:11434"
    openai_api_key: str = ""


settings = Settings()
