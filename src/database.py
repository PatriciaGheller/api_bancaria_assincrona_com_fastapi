import databases
import sqlalchemy as sa
from src.core.config import settings

# Banco assíncrono
database = databases.Database(settings.db_url)
metadata = sa.MetaData()

# Engine síncrono para migrations
if settings.ambiente == "producao":
    engine = sa.create_engine(settings.db_url)
else:
    engine = sa.create_engine(
        settings.db_url,
        connect_args={"check_same_thread": False}
    )
