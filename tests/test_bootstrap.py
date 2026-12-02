"""Testes para bootstrap."""
from freelance_hunter.bootstrap import bootstrap
from freelance_hunter.database.session import create_session_factory
from freelance_hunter.repositories.taxonomy import TaxonomyRepository


def test_bootstrap_creates_schema_and_seeds():
    """Teste básico: bootstrap cria schema e popula taxonomia."""
    # Usar banco em memória
    database_url = "sqlite://"
    
    bootstrap(database_url)
    
    # Verificar que taxonomia foi criada
    session_factory = create_session_factory(database_url)
    session = session_factory()
    try:
        taxonomy_repo = TaxonomyRepository(session)
        areas = taxonomy_repo.list_areas()
        
        assert len(areas) == 2
        area_names = {a.name for a in areas}
        assert "Tecnologia da Informação" in area_names
        assert "Administração" in area_names
    finally:
        session.close()
