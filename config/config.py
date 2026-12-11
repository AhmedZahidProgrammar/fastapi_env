from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# Project root (one level above this config/ package)
BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    app_name: str = "Awesome API"
    admin_email: str
    items_per_user: int = 50

    model_config = SettingsConfigDict(env_file=BASE_DIR / ".env")
