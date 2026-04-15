from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from typing import Generator
import os
from dotenv import load_dotenv

load_dotenv()

DB_DIR = os.path.join(os.path.dirname(__file__), "db")
os.makedirs(DB_DIR, exist_ok=True)

# Chemin pou fichye baz done
DB_PATH = os.path.join(DB_DIR, "my_db.db")

# URL baz done
DATABASE_URL = f"sqlite:///{DB_PATH}"

# Kreye engine
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
    echo=False
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Generator[Session, None, None]:
    """Dependency pou jwenn session baz done"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """Inisyalize baz done - Kreye tout tab yo"""
    from models import Base
    Base.metadata.create_all(bind=engine)


def drop_db():
    """Supprime tout tab yo (pou devlopman sèlman)"""
    from models import Base
    Base.metadata.drop_all(bind=engine)