from repositories.category_repository import CategoryRepository
from repositories.tag_repository import TagRepository
from repositories.task_repository import TaskRepository


class ListTasksUseCase:
    def __init__(
        self,
        task_repo: TaskRepository,
        category_repo: CategoryRepository,
        tag_repo: TagRepository,
    ):
        self.task_repo = task_repo
        self.category_repo = category_repo
        self.tag_repo = tag_repo


async def execute(self, limit=20, cursor=None, category_id=None, tag_id=None):
    items, next_cursor = await self.task_repo.list_tasks(
        limit=limit, cursor=cursor, category_id=category_id, tag_id=tag_id
    )
    results = []
    for it in items:
        task_oid = it["_id"]
        cat_oids = await self.task_repo.get_categories_for_task(task_oid)
        tag_oids = await self.task_repo.get_tags_for_task(task_oid)
        cats = [{"id": str(c)} for c in cat_oids]
        tags = [{"id": str(t)} for t in tag_oids]
        it_obj = {
            "id": str(it["_id"]),
            "title": it.get("title"),
            "description": it.get("description"),
            "due_date": it.get("due_date"),
            "status": it.get("status"),
            "deleted": it.get("deleted", False),
            "categories": cats,
            "tags": tags,
        }
        results.append(it_obj)
    return {"items": results, "next_cursor": next_cursor}
