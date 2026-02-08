from sqlalchemy.sql.coercions import name
from datetime import datetime, timezone
import uuid
from sqlmodel import SQLModel, Field

class Todo(SQLModel, table=True):
    __tablename__ = "todos"

    id: uuid.UUID = Field(primary_key=True, default_factory=uuid.uuid4)
    title: str 
    description: str = Field(nullable=True) 
    is_completed: bool = Field(nullable=True, default=False) 
    created_at: datetime = Field(nullable=True, default_factory=datetime.now)
    updated_at: datetime = Field(nullable=True, default_factory=datetime.now, sa_column_kwargs={"onupdate": datetime.now})
