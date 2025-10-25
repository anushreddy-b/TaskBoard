from repositories.category_repository import CategoryRepository
from repositories.tag_repository import TagRepository
from repositories.task_repository import TaskRepository


class CreateTaskUseCase:
    def __init__(
        self,
        task_repo: TaskRepository,
        category_repo: CategoryRepository,
        tag_repo: TagRepository,
    ):
        self.task_repo = task_repo
        self.category_repo = category_repo
        self.tag_repo = tag_repo

    async def execute(self, payload: dict, category_ids: list, tag_ids: list):

        task_id = await self.task_repo.create(payload, category_ids, tag_ids)
        return task_id
