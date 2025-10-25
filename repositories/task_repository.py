from bson import ObjectId
from datetime import datetime


class TaskRepository:
    def __init__(self, db):
        self.collection = db["tasks"]
        self.tasks_categories = db["tasks_categories"]
        self.tasks_tags = db["tasks_tags"]

    async def create(self, payload: dict, category_ids: list, tag_ids: list):
        payload.update({"deleted": False, "created_at": datetime.utcnow()})
        res = await self.collection.insert_one(payload)
        task_id = res.inserted_id
        if category_ids:
            docs = [
                {"task_id": task_id, "category_id": ObjectId(cid)}
                for cid in category_ids
            ]
            await self.tasks_categories.insert_many(docs)
        if tag_ids:
            docs = [{"task_id": task_id, "tag_id": ObjectId(tid)} for tid in tag_ids]
            await self.tasks_tags.insert_many(docs)
            return str(task_id)

    async def get(self, task_id: str):
        return await self.collection.find_one({"_id": ObjectId(task_id)})

    async def soft_delete(self, task_id: str):
        await self.collection.update_one(
            {"_id": ObjectId(task_id)}, {"$set": {"deleted": True}}
        )

    async def update_status(self, task_id: str, status: str):
        await self.collection.update_one(
            {"_id": ObjectId(task_id)}, {"$set": {"status": status}}
        )

    async def list_tasks(
        self,
        limit: int = 20,
        cursor: str = None,
        category_id: str = None,
        tag_id: str = None,
    ):
        q = {"deleted": False}
        if cursor:
            try:
                q["_id"] = {"$gt": ObjectId(cursor)}
            except Exception:
                pass
        if category_id:
            cat_oid = ObjectId(category_id)
            rels = self.tasks_categories.find({"category_id": cat_oid})
            task_ids = [r["task_id"] async for r in rels]
            q["_id"] = {"$in": task_ids}
        if tag_id:
            tag_oid = ObjectId(tag_id)
            rels = self.tasks_tags.find({"tag_id": tag_oid})
            task_ids = [r["task_id"] async for r in rels]
            q["_id"] = {"$in": task_ids}

        cursor_db = self.collection.find(q).sort([("_id", 1)]).limit(limit)
        items = [doc async for doc in cursor_db]
        next_cursor = None
        if items:
            next_cursor = str(items[-1]["_id"])
            return items, next_cursor

    async def get_categories_for_task(self, task_oid):
        rels = self.tasks_categories.find({"task_id": task_oid})
        cat_oids = [r["category_id"] async for r in rels]
        return cat_oids

    async def get_tags_for_task(self, task_oid):
        rels = self.tasks_tags.find({"task_id": task_oid})
        tag_oids = [r["tag_id"] async for r in rels]
        return tag_oids
