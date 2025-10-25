from fastapi import APIRouter, Request

from schemas.tag_schema import TagCreate


router = APIRouter()


@router.post("/", status_code=201)
async def create_tag(payload: TagCreate, request: Request):
    db = request.app.state.db
    res = await db["tags"].insert_one(payload.model_dump())
    return {"id": str(res.inserted_id), **payload.model_dump()}
