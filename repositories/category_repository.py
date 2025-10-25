from bson import ObjectId


class CategoryRepository:
    def __init__(self, db):
        self.collection = db["categories"]

    async def create(self, payload: dict):
        res = await self.collection.insert_one(payload)
        return str(res.inserted_id)

    async def get_by_id(self, id: str):
        doc = await self.collection.find_one({"_id": ObjectId(id)})
        return doc

    async def list_by_ids(self, ids: list):
        oids = [ObjectId(i) for i in ids]
        cursor = self.collection.find({"_id": {"$in": oids}})
        return [doc async for doc in cursor]
