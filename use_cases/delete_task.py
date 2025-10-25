from repositories.task_repository import TaskRepository


class DeleteTaskUseCase:
    def __init__(self, task_repo: TaskRepository):
        self.task_repo = task_repo

    async def execute(self, task_id: str):
        await self.task_repo.soft_delete(task_id)
        return True
