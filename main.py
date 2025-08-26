from fastapi import FastAPI, Depends
from sqlmodel import Session, SQLModel
from db import engine, get_session
from models import Client

app = FastAPI(title="Ecoenergix API")

# Crear tablas automáticamente
@app.on_event("startup")
def on_startup():
    SQLModel.metadata.create_all(engine)

@app.post("/clients/")
def create_client(client: Client, session: Session = Depends(get_session)):
    session.add(client)
    session.commit()
    session.refresh(client)
    return client

@app.get("/clients/")
def list_clients(session: Session = Depends(get_session)):
    return session.query(Client).all()
