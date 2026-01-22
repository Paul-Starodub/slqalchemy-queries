from typing import Generator
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from config import settings

sync_engine = create_engine(settings.DATABASE_URL_psycopg, echo=True)
SessionLocal = sessionmaker(sync_engine)


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
