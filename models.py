from typing import Optional
from sqlmodel import SQLModel, Field

# Modelo de cliente
class Client(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    full_name: str
    email: str
    phone: Optional[str] = None
