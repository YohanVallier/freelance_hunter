"""Configuração da aplicação."""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Configurações da aplicação."""
    
    database_url: str = "sqlite:///freelance_hunter.db"
    log_level: str = "INFO"
    llm_api_key: str = ""
    llm_base_url: str = "https://api.openai.com/v1"
    llm_model: str = "gpt-4o-mini"
    
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )
