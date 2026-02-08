from pydantic import BaseModel, Field

class TodoRequest(BaseModel):
    title: str = Field(min_length=1)
    description: str | None = Field(default=None, min_length=1)
    is_completed: bool = False

class TodoResponse(BaseModel):
    id: str
    title: str
    description: str | None = None
    is_completed: bool

class TodoSearchParams(BaseModel):
    title: str | None = Field(default=None, min_length=1)
    is_completed: bool | None = None

class TodoUpdateRequest(BaseModel):
    title: str | None = Field(default=None, min_length=1)
    description: str | None = Field(default=None, min_length=1)
    is_completed: bool | None = None
