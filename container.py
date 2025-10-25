from punq import Container
from config import settings  # import your Pydantic settings
from repositories.category_repository import CategoryRepository
from repositories.tag_repository import TagRepository
from repositories.task_repository import TaskRepository
from use_cases.create_task import CreateTaskUseCase
from use_cases.list_tasks import ListTasksUseCase
from use_cases.update_task_status import UpdateTaskStatusUseCase
from use_cases.delete_task import DeleteTaskUseCase


def create_container(db):
    container = Container()

    # Register global settings (Pydantic config)
    container.register(service=type(settings), instance=settings)

    # Register repositories (with db factory)
    container.register(
        service=CategoryRepository, factory=lambda: CategoryRepository(db)
    )
    container.register(service=TagRepository, factory=lambda: TagRepository(db))
    container.register(service=TaskRepository, factory=lambda: TaskRepository(db))

    # Register use cases (they depend on repositories)
    container.register(service=CreateTaskUseCase)
    container.register(service=ListTasksUseCase)
    container.register(service=UpdateTaskStatusUseCase)
    container.register(service=DeleteTaskUseCase)

    return container
