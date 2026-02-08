# FastAPI Todo App

A simple todo application built with FastAPI.

## Features

- Create, read, update, and delete todos
- Fast and modern API built with FastAPI
- Easy to use and extend

## Requirements

- Python 3.13+
- FastAPI
- Uvicorn
- Pydantic
- Alembic
- SQLModel

## Installation

```bash
uv add fastapi scalar-fastapi pydantic uvicorn pydantic-settings alembic sqlmodel
```

## Usage

1. Start the server:
```bash
make dev
```

2. Open your browser to `http://localhost:8000/scalar` to interact with the API

## API Endpoints

- `GET /api/v1/todos` - Get all todos
- `POST /api/v1/todos` - Create a new todo
- `PATCH /api/v1/todos/{id}` - Update a todo
- `DELETE /api/v1/todos/{id}` - Delete a todo

## License

MIT
