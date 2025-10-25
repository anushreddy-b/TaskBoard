from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "TaskBoard"
    mongo_uri: str = "mongodb://localhost:27017"
    mongo_db: str = "taskboard_db"
    environment: str = "development"

    # Load from .env file if exists
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


# Singleton instance
settings = Settings()
