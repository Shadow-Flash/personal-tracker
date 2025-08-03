from datetime import datetime
from sqlmodel import SQLModel, Field


class Users(SQLModel, table=True):
    id: int = Field(primary_key=True)
    email: str = Field(sa_column_kwargs={"unique": True, "nullable": False})
    name: str
    is_active: bool = Field(default_factory=True)
    created_at: datetime = Field(default_factory=datetime.now())
