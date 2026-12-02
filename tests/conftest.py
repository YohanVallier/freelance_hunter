"""Configuração de fixtures para testes."""
import pytest
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import StaticPool
from freelance_hunter.database.base import Base
from freelance_hunter.repositories.profile import ProfileRepository
from freelance_hunter.repositories.taxonomy import TaxonomyRepository
from freelance_hunter.repositories.memory import MemoryRepository


def _set_sqlite_pragma(dbapi_conn, connection_record) -> None:
    """Habilita foreign keys no SQLite."""
    cursor = dbapi_conn.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()


@pytest.fixture
def engine():
    """Cria engine de teste em memória."""
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool
    )
    event.listen(engine, "connect", _set_sqlite_pragma)
    Base.metadata.create_all(engine)
    return engine


@pytest.fixture
def session(engine):
    """Cria sessão de teste."""
    SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)
    session = SessionLocal()
    yield session
    session.close()


@pytest.fixture
def profile_repo(session: Session):
    """Cria repositório de perfis."""
    return ProfileRepository(session)


@pytest.fixture
def taxonomy_repo(session: Session):
    """Cria repositório de taxonomia."""
    return TaxonomyRepository(session)


@pytest.fixture
def memory_repo(session: Session):
    """Cria repositório de memória."""
    return MemoryRepository(session)


@pytest.fixture
def seeded_taxonomy(taxonomy_repo: TaxonomyRepository):
    """Popula taxonomia inicial."""
    taxonomy_repo.seed_initial_taxonomy()
    return taxonomy_repo
