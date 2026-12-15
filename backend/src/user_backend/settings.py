from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8"
    )

    SERVER_ADDR: str = "0.0.0.0"
    SERVER_PORT: int = 8080

    DB_ADDR: str
    DB_USER: str
    DB_PASSWORD: str
    DB_PORT: int = 5432
    DB_NAME: str


settings = Settings()

