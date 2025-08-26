from sqlmodel import SQLModel, create_engine, Session

# Base de datos local (archivo SQLite)
DATABASE_URL = "sqlite:///./ecoenergix.db"
engine = create_engine(DATABASE_URL, echo=True)

def get_session():
    with Session(engine) as session:
        yield session
