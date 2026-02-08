from app.router.todo import todo_router
from fastapi import FastAPI
from app.core.settings import settings
from scalar_fastapi import get_scalar_api_reference

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION,
)

app.include_router(todo_router, prefix="/api/v1")

@app.get("/scalar", include_in_schema=False)
def get_scalar():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title=app.title,
    )
