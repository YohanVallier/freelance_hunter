"""Configuração da aplicação."""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Configurações da aplicação."""
    
    database_url: str = "sqlite:///freelance_hunter.db"
    log_level: str = "INFO"
    
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )
