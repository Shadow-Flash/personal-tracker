from datetime import datetime
from sqlmodel import SQLModel, Field


class Topics(SQLModel, table=True):
    id: int = Field(primary_key=True)
    title: str = Field(sa_column_kwargs={"nullable": False})
    description: str = Field(sa_column_kwargs={"nullable": False})
    user_id: int = Field(foreign_key="users.id")
    created_at: datetime = Field(default_factory=datetime.now())
    updated_at: datetime = Field(default_factory=datetime.now())
