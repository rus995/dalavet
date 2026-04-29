from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    alemplus_api_key: str = ""
    alemplus_base_url: str = "https://api.alem.ai/v1"
    whisper_model: str = "whisper-large-v3"
    database_url: str = "postgresql://dalavet:dalavet@localhost:5432/dalavet"
    log_level: str = "INFO"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
