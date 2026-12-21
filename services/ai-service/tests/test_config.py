from app.config import settings


def test_settings_loaded():
    assert settings.kafka_bootstrap_servers is not None
