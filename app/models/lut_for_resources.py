from datetime import datetime
from sqlmodel import SQLModel, Field
from sqlalchemy import Enum as SqlEnum, PrimaryKeyConstraint
from app.enums import AttachedTypes


class LookUpTable_For_Resources(SQLModel, table=True):
    __table_args__ = (PrimaryKeyConstraint("resource_id", "attached_id"),)
    resource_id: int = Field(foreign_key="resources.id")
    attached_id: int
    attached_type: AttachedTypes = Field(
        sa_column=SqlEnum(AttachedTypes, name="attached_types", nullable=False),
    )
    created_at: datetime = Field(default_factory=datetime.now())
    updated_at: datetime = Field(default_factory=datetime.now())
