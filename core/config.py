from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    BOT_TOKEN: str
    SPORTS_API_KEY: str

    DB_HOST: str = "localhost"
    DB_PORT: int = 5432
    DB_NAME: str = "sports_tracker"
    DB_USER: str = "postgres"
    DB_PASSWORD: str

    DEBUG: bool = True

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()