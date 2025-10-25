from bson import ObjectId


class TagRepository:
    def __init__(self, db):
        self.collection = db["tags"]

    async def create(self, payload: dict):
        res = await self.collection.insert_one(payload)
        return str(res.inserted_id)

    async def get_by_id(self, id: str):
        return await self.collection.find_one({"_id": ObjectId(id)})

    async def list_by_ids(self, ids: list):
        oids = [ObjectId(i) for i in ids]
        cursor = self.collection.find({"_id": {"$in": oids}})
        return [doc async for doc in cursor]
