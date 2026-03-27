from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    mongo_uri: str = "mongodb://localhost:27017"
    mongo_db: str = "slmbot"

    cors_origins: str = "http://localhost:8080,http://127.0.0.1:8080,http://localhost:5500,http://127.0.0.1:5500,http://localhost:3000,http://localhost:5173"
    top_k: int = 5
    low_confidence_threshold: float = 0.35

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()
