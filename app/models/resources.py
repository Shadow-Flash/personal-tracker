from datetime import datetime
from sqlmodel import SQLModel, Field
from sqlalchemy import Enum as SqlEnum
from app.enums import ResourceTypes


class Resources(SQLModel, table=True):
    id: int = Field(primary_key=True)
    title: str = Field(sa_column_kwargs={"nullable": False})
    url: str
    user_id: int = Field(foreign_key="users.id")
    resource_type: ResourceTypes = Field(
        sa_column=SqlEnum(ResourceTypes, name="resource_types", nullable=False),
    )
    created_at: datetime = Field(default_factory=datetime.now())
    updated_at: datetime = Field(default_factory=datetime.now())
