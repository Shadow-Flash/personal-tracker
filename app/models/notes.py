from datetime import datetime
from sqlmodel import SQLModel, Field


class Notes(SQLModel, table=True):
    id: int = Field(primary_key=True)
    content: str = Field(sa_column_kwargs={"nullable": False})
    topic_id: int = Field(foreign_key="topics.id")
    created_at: datetime = Field(default_factory=datetime.now())
    updated_at: datetime = Field(default_factory=datetime.now())
