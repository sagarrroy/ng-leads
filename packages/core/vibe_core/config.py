"""Environment configuration — validated at startup via Pydantic Settings."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    # Database
    database_url: str = "postgresql://postgres:postgres@localhost:5432/vibe_leadgen"

    # Redis
    redis_url: str = "redis://localhost:6379/0"

    # AI APIs
    anthropic_api_key: str | None = None
    groq_api_key: str | None = None

    # Groq model defaults
    groq_fast_model: str = "llama-3.1-8b-instant"
    groq_strong_model: str = "llama-3.3-70b-versatile"

    # SMTP
    smtp_host: str | None = None
    smtp_port: int = 587
    smtp_user: str | None = None
    smtp_password: str | None = None
    smtp_from_email: str | None = None
    smtp_from_name: str = "Vibe Lead Generator"

    # SendGrid
    sendgrid_api_key: str | None = None

    # App
    app_url: str = "http://localhost:3000"
    api_url: str = "http://localhost:8000"
    environment: str = "development"
    log_level: str = "INFO"

    # Scraping
    crawlee_storage_dir: str = "./data/scraping"


settings = Settings()
