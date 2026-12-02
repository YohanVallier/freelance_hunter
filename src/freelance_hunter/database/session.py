"""Gerenciamento de sessões do banco de dados."""
from sqlalchemy import create_engine, event, Engine
from sqlalchemy.pool import StaticPool
from sqlalchemy.orm import sessionmaker, Session


def _set_sqlite_pragma(dbapi_conn, connection_record) -> None:
    """
    Habilita foreign keys no SQLite.
    
    Args:
        dbapi_conn: Conexão DBAPI
        connection_record: Registro de conexão
    """
    cursor = dbapi_conn.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()


# Engine cache to reuse connections, especially for in-memory SQLite
_engine_cache: dict[str, Engine] = {}


def _is_sqlite_memory(url: str) -> bool:
    """Returns True when the URL points to a SQLite in-memory database (one per process)."""
    # "sqlite://" (empty path) or explicit in-memory URL
    return url in ("sqlite://", "sqlite:///:memory:")


def create_session_factory(database_url: str) -> sessionmaker[Session]:
    """
    Cria uma factory de sessões.
    
    Args:
        database_url: URL de conexão com o banco de dados
        
    Returns:
        Factory de sessões
    """
    engine = get_engine(database_url)
    return sessionmaker(bind=engine, expire_on_commit=False)


def get_engine(database_url: str) -> Engine:
    """
    Cria e retorna um engine do SQLAlchemy.
    
    Args:
        database_url: URL de conexão com o banco de dados
        
    Returns:
        Engine do SQLAlchemy
    """
    # Reutilizar engine em cache quando possível (importante para SQLite em memória)
    global _engine_cache
    if database_url in _engine_cache:
        return _engine_cache[database_url]

    create_engine_kwargs: dict = {}
    # Configurações especiais para banco SQLite em memória
    if _is_sqlite_memory(database_url):
        create_engine_kwargs.update(
            {
                "poolclass": StaticPool,
                "connect_args": {"check_same_thread": False},
            }
        )

    engine = create_engine(database_url, **create_engine_kwargs)

    # Habilitar foreign keys para SQLite (executado uma vez por engine)
    if database_url.startswith("sqlite"):
        event.listen(engine, "connect", _set_sqlite_pragma)

    _engine_cache[database_url] = engine
    return engine
