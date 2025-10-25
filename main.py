from fastapi import FastAPI
from motor.motor_asyncio import AsyncIOMotorClient

from config import settings
from container import create_container
from controllers.category_controller import router as category_router
from controllers.tag_controller import router as tag_router
from controllers.task_controller import router as task_router


app = FastAPI(title=settings.app_name)


@app.on_event("startup")
async def startup_event():
    # Configure MongoDB via Pydantic settings
    app.state.mongo_client = AsyncIOMotorClient(settings.mongo_uri)
    app.state.db = app.state.mongo_client[settings.mongo_db]
    # Initialize dependency container
    app.state.container = create_container(app.state.db)


@app.on_event("shutdown")
async def shutdown_event():
    app.state.mongo_client.close()


# Register routers
app.include_router(category_router, prefix="/categories", tags=["categories"])
app.include_router(tag_router, prefix="/tags", tags=["tags"])
app.include_router(task_router, prefix="/tasks", tags=["tasks"])
