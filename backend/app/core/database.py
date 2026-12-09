from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

from app.core.config import settings

#database engine
engine = create_engine(
    settings.DATABASE_URL,
    echo = True
)

#session factory
SessionLocal = sessionmaker(
    bind = engine,
    autoflush = False,
    autocommit = False
)

#base class for db models
class Base(DeclarativeBase):
    pass

def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()

