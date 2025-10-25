from fastapi import APIRouter, Request, Query, HTTPException
from schemas.task_schema import TaskCreate


router = APIRouter()


@router.post("/", status_code=201)
async def create_task(payload: TaskCreate, request: Request):
    container = request.app.state.container
    task_repo = request.app.state.container.resolve("factory") if False else None
    db = request.app.state.db
    task = payload.model_dump()
    if task.get("due_date"):
        task["due_date"] = str(task["due_date"])
    task_collection = db["tasks"]
    res = await task_collection.insert_one(
        {k: v for k, v in task.items() if k not in ("category_ids", "tag_ids")}
    )
    task_id = res.inserted_id
    if payload.category_ids:
        await db["tasks_categories"].insert_many(
            [
                {"task_id": task_id, "category_id": __import__("bson").ObjectId(cid)}
                for cid in payload.category_ids
            ]
        )
    if payload.tag_ids:
        await db["tasks_tags"].insert_many(
            [
                {"task_id": task_id, "tag_id": __import__("bson").ObjectId(tid)}
                for tid in payload.tag_ids
            ]
        )
    return {"id": str(task_id)}


@router.get("/")
async def list_tasks(
    request: Request,
    limit: int = Query(20, gt=0, le=100),
    cursor: str = None,
    category_id: str = None,
    tag_id: str = None,
):
    db = request.app.state.db
    q = {"deleted": False}
    if cursor:
        from bson import ObjectId

        try:
            q["_id"] = {"$gt": ObjectId(cursor)}
        except Exception:
            raise HTTPException(status_code=400, detail="Invalid cursor")
    if category_id:
        # find task_ids from relation
        rels = db["tasks_categories"].find(
            {"category_id": __import__("bson").ObjectId(category_id)}
        )
        task_ids = [r["task_id"] async for r in rels]
        q["_id"] = {"$in": task_ids}
    if tag_id:
        rels = db["tasks_tags"].find({"tag_id": __import__("bson").ObjectId(tag_id)})
        task_ids = [r["task_id"] async for r in rels]
        q["_id"] = {"$in": task_ids}
    cursor_db = db["tasks"].find(q).sort([("_id", 1)]).limit(limit)
    items = [doc async for doc in cursor_db]
    next_cursor = None
    if items:
        next_cursor = str(items[-1]["_id"])
    # Minimal response
    results = []
    for it in items:
        task_id = it["_id"]
        cats = [
            {"id": str(c["category_id"])}
            async for c in db["tasks_categories"].find({"task_id": task_id})
        ]
        tags = [
            {"id": str(t["tag_id"])}
            async for t in db["tasks_tags"].find({"task_id": task_id})
        ]
        results.append(
            {
                "id": str(task_id),
                "title": it.get("title"),
                "status": it.get("status"),
                "categories": cats,
                "tags": tags,
            }
        )
    return {"items": results, "next_cursor": next_cursor}


@router.patch("/{task_id}/status")
async def update_status(task_id: str, status: str, request: Request):
    db = request.app.state.db
    from bson import ObjectId

    res = await db["tasks"].update_one(
        {"_id": ObjectId(task_id)}, {"$set": {"status": status}}
    )
    if res.matched_count == 0:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"ok": True}


@router.delete("/{task_id}")
async def delete_task(task_id: str, request: Request):
    db = request.app.state.db
    from bson import ObjectId

    res = await db["tasks"].update_one(
        {"_id": ObjectId(task_id)}, {"$set": {"deleted": True}}
    )
    if res.matched_count == 0:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"ok": True}
