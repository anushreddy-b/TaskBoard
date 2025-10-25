from fastapi import APIRouter, Depends, Request

from schemas.category_schema import CategoryCreate


router = APIRouter()


@router.post("/", status_code=201)
async def create_category(payload: CategoryCreate, request: Request):
    db = request.app.state.db
    res = await db["categories"].insert_one(payload.model_dump())
    return {"id": str(res.inserted_id), **payload.model_dump()}
