from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME: str = "FastAPI Todo App"
    VERSION: str = "0.0.1"
    ADMIN_EMAIL: str = "xardhix@gmail.com"

    model_config = SettingsConfigDict(
        env_file=".env",
    )

settings = Settings()
