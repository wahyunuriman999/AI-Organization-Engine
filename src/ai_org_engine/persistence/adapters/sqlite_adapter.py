</Agent System Instructions>
<==========================================>

"""
SQLite persistence adapter.
"""
from sqlalchemy import event, Engine

class SQLiteAdapter:
    """Configuration adapter for SQLite databases."""
    
    @staticmethod
    def configure_engine(engine: Engine) -> None:
        """Configures SQLite engine to use WAL and foreign keys."""
        
        @event.listens_for(engine, "connect")
        def set_sqlite_pragma(dbapi_connection, connection_record):
            cursor = dbapi_connection.cursor()
            cursor.execute("PRAGMA foreign_keys=ON")
            cursor.execute("PRAGMA journal_mode=WAL")
            cursor.close()
