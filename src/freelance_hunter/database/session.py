"""Gerenciamento de sessões do banco de dados."""
from sqlalchemy import create_engine, event, Engine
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


def create_session_factory(database_url: str) -> sessionmaker[Session]:
    """
    Cria uma factory de sessões.
    
    Args:
        database_url: URL de conexão com o banco de dados
        
    Returns:
        Factory de sessões
    """
    engine = create_engine(database_url)
    
    # Habilitar foreign keys para SQLite
    if database_url.startswith("sqlite"):
        event.listen(engine, "connect", _set_sqlite_pragma)
    
    return sessionmaker(bind=engine, expire_on_commit=False)


def get_engine(database_url: str) -> Engine:
    """
    Cria e retorna um engine do SQLAlchemy.
    
    Args:
        database_url: URL de conexão com o banco de dados
        
    Returns:
        Engine do SQLAlchemy
    """
    engine = create_engine(database_url)
    
    # Habilitar foreign keys para SQLite
    if database_url.startswith("sqlite"):
        event.listen(engine, "connect", _set_sqlite_pragma)
    
    return engine
