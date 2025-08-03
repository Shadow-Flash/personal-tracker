from datetime import datetime
from sqlmodel import SQLModel, Field


class Tags(SQLModel, table=True):
    id: int = Field(primary_key=True)
    name: str = Field(sa_column={"nullable": False})
    resource_id: int = Field(sa_column={"nullable": True})
    note_id: int = Field(sa_column={"nullable": True})
    created_at: datetime = Field(default_factory=datetime.now())
    updated_at: datetime = Field(default_factory=datetime.now())
