from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # Application
    app_name: str = "AI Policy & Compliance Assistant"
    app_env: str = "development"
    debug: bool = True
    log_level: str = "INFO"
    secret_key: str = "change-me-to-a-random-secret-key"

    # Database
    database_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/compliance_db"

    # Vector Database
    qdrant_url: str = "http://localhost:6333"
    qdrant_collection: str = "policy_documents"

    # LLM Providers
    openai_api_key: str = ""
    anthropic_api_key: str = ""
    ollama_base_url: str = "http://localhost:11434"
    llm_provider: str = "openai"
    llm_model: str = "gpt-4o-mini"

    # Embeddings
    embedding_provider: str = "sentence-transformers"
    embedding_model: str = "all-MiniLM-L6-v2"

    # JWT
    jwt_secret_key: str = "change-me-to-a-random-jwt-secret"
    jwt_algorithm: str = "HS256"
    jwt_access_token_expire_minutes: int = 30
    jwt_refresh_token_expire_days: int = 7

    # File Upload
    max_upload_size_mb: int = 50
    upload_dir: Path = Field(default=Path("./uploads"))
    allowed_file_types: str = "pdf,docx,txt,md,csv,json"

    # CORS
    cors_origins: str = "http://localhost:3000,http://localhost:8501"

    # Observability
    enable_tracing: bool = False

    @property
    def max_upload_size_bytes(self) -> int:
        return self.max_upload_size_mb * 1024 * 1024

    @property
    def allowed_file_types_list(self) -> list[str]:
        return [ft.strip() for ft in self.allowed_file_types.split(",")]

    @property
    def cors_origins_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",")]


settings = Settings()
