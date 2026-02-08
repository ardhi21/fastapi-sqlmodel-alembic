from app.models.database import Todo
from sqlmodel import select, text
from app.models.engine import get_db
from app.utils.query_params import standard_params
from sqlalchemy.engine import util
import uuid
from app.schema.todo import TodoResponse, TodoRequest, TodoSearchParams, TodoUpdateRequest
from fastapi import APIRouter, Query, Depends, status, HTTPException

todo_router = APIRouter(tags=["Todo"])

@todo_router.get("/todos", status_code=status.HTTP_200_OK)
def get_todos(todo_search_params = Depends(TodoSearchParams), standard_params = Depends(standard_params), db = Depends(get_db)):
    stmt = select(Todo).order_by(text("created_at DESC"))

    for field, value in todo_search_params.model_dump().items():
        if value is not None:
            column = getattr(Todo, field)
            if column is not None:
                if column is Todo.title:
                    stmt = stmt.where(column.contains(value))
                else:
                    stmt = stmt.where(column == value)

    result = db.exec(stmt)
    todos = result.all()

    return todos

@todo_router.post("/todos", status_code=status.HTTP_201_CREATED)
def create_todos(body: TodoRequest, db = Depends(get_db)):
    try:
        new_todo = Todo(title=body.title, description=body.description, is_completed=body.is_completed)
        db.add(new_todo)
        db.commit()
        db.refresh(new_todo)

        return {"message": "Todo created successfully", "data": new_todo}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e)) 

@todo_router.patch("/todos/{todo_id}", status_code=status.HTTP_200_OK)
def update_todos(todo_id: str, todo_update: TodoUpdateRequest, db = Depends(get_db)):
    try:
        todo_id_uuid = uuid.UUID(todo_id)
    except ValueError:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid UUID format") 

    todo = db.get(Todo, todo_id_uuid)

    if not todo:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")
    
    todo_data = todo_update.model_dump(exclude_unset=True)

    for key, value in todo_data.items():
        setattr(todo, key, value)

    try:
        db.add(todo)
        db.commit()
        db.refresh(todo)
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

    return todo

@todo_router.delete("/todos/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todos(todo_id: str, db = Depends(get_db)):
    try:
        todo_id_uuid = uuid.UUID(todo_id)
    except ValueError:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid UUID format")

    todo = db.get(Todo, todo_id_uuid)

    if not todo:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")
        
    db.delete(todo)
    db.commit()
    return {"message": "Todo \"{todo.title}\" deleted successfully"}
