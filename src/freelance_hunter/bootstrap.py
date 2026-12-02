"""Inicialização e bootstrap da aplicação."""
from freelance_hunter.core.config import Settings
from freelance_hunter.core.logging import setup_logging
from freelance_hunter.database.base import Base
from freelance_hunter.database.session import get_engine, create_session_factory
from freelance_hunter.repositories.taxonomy import TaxonomyRepository

# Importar todos os modelos para garantir que sejam registrados
from freelance_hunter.models.profile import (
    Profile, Experience, Education, Certification,
    Language, Competency, PortfolioProject, PortfolioLink,
    CommercialPreference, CommercialMinimum
)
from freelance_hunter.models.taxonomy import Area, SubArea
from freelance_hunter.models.memory import SearchConfig, SearchFilter, LearnedGuideline


def bootstrap(database_url: str | None = None) -> None:
    """
    Inicializa a aplicação.
    
    Configura logging, cria as tabelas do banco de dados e popula
    a taxonomia inicial. Não cria perfil nem configuração de busca.
    
    Args:
        database_url: URL do banco de dados (opcional, usa settings se não fornecido)
    """
    # Carregar configurações
    settings = Settings()
    
    # Configurar logging
    setup_logging(settings.log_level)
    
    # Usar URL fornecida ou da configuração
    db_url = database_url or settings.database_url
    
    # Criar engine e tabelas
    engine = get_engine(db_url)
    Base.metadata.create_all(engine)
    
    # Criar sessão e popular taxonomia
    session_factory = create_session_factory(db_url)
    session = session_factory()
    try:
        taxonomy_repo = TaxonomyRepository(session)
        taxonomy_repo.seed_initial_taxonomy()
    finally:
        session.close()
