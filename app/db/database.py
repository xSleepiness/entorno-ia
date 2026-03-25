from sqlalchemy import text
from sqlalchemy import create_engine

from app.core.config import settings

engine = create_engine(settings.database_url, pool_pre_ping=True)


def check_db_connection() -> bool:
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        return True
    except Exception:
        return False
