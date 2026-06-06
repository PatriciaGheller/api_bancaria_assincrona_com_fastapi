import databases
import sqlalchemy as sa
from sqlalchemy.orm import declarative_base
from src.core.config import settings

# Banco assíncrono
database = databases.Database(settings.db_url)
metadata = sa.MetaData()

# Declarative Base para os modelos
Base = declarative_base(metadata=metadata)

# Engine síncrono para migrations
if settings.ambiente == "producao":
    engine = sa.create_engine(settings.db_url)
else:
    engine = sa.create_engine(
        settings.db_url,
        connect_args={"check_same_thread": False}
    )
