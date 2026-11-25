# create connection with database
from sqlalchemy import create_engine

# DeclarativeBase : base class for tables
# sessionmaker : factory for create sessions
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# Database URL
# /// : separator for file path
# ./prognose.db : prognose.db file in current file
DATABASE_URL = "sqlite:///./prognose.db"

# check_same_thread: False = only needed for SQLite for handling requests from different threads
engine = create_engine(DATABASE_URL, connect_args = {"check_same_thread": False})

# bind = engine : connect to this engine
# autocommit = False : save only after calling commit() for safety
SessionLocal = sessionmaker(bind = engine, autoflush = False, autocommit = False)

class Base(DeclarativeBase):
    pass

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        