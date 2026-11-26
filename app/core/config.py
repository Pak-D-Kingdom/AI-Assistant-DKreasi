import os
from functools import lru_cache
from typing import List
from pydantic_settings import BaseSettings, SettingsConfigDict

# Pastikan SentenceTransformer / HuggingFace tidak mencoba memanggil jaringan jika offline
os.environ.setdefault("HF_HUB_OFFLINE", "1")
os.environ.setdefault("TRANSFORMERS_OFFLINE", "1")


class Settings(BaseSettings):
    APP_NAME: str = "ai-assistant-dkreasi"
    APP_ENV: str = "local"
    DEBUG: bool = True
    PORT: int = 8001
    HOST: str = "0.0.0.0"

    # CORS
    ALLOWED_ORIGINS: str = "http://localhost:8000,http://127.0.0.1:8000,http://localhost:8001,http://127.0.0.1:8001,http://localhost:8002,http://127.0.0.1:8002,http://localhost:8003,http://127.0.0.1:8003,http://localhost:3000,https://webia.id,https://d-kreasi.com,https://dkarsa.id"

    # LLM Settings (9router / OpenAI-compatible Gateway)
    LLM_BASE_URL: str = "http://localhost:20128/v1"
    LLM_API_KEY: str = ""
    LLM_MODEL: str = "d-kreasi"
    LLM_TEMPERATURE: float = 0.2
    LLM_MAX_TOKENS: int = 2048
    LLM_TIMEOUT: int = 60
    CHAT_RATE_LIMIT_PER_MINUTE: int = 60

    # Database & Storage
    BASE_DIR: str = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    DATABASE_URL: str = f"sqlite+aiosqlite:///{os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'data', 'app.db')}"
    FAISS_BASE_PATH: str = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data", "faiss_index")
    EMBEDDING_MODEL: str = "intfloat/multilingual-e5-small"

    # Customer Support WhatsApp Handoff
    AI_CS_WHATSAPP: str = "6289603056349"
    AI_CS_DEFAULT_MESSAGE: str = "Halo CS, saya ingin berkonsultasi mengenai layanan D-KREASI."
    INTERNAL_API_KEY: str = ""

    model_config = SettingsConfigDict(
        env_file=os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), ".env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def cors_origins(self) -> List[str]:
        return [origin.strip() for origin in self.ALLOWED_ORIGINS.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
