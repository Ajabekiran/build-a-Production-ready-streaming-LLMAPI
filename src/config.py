from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str 
    environment: str
    api_key: str
    llm_model: str
    rate_limit: int
    rate_window_seconds: int

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )

settings = Settings()