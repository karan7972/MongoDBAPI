from fastapi import FastAPI
from pydantic import BaseModel
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")

app = FastAPI()

client = AsyncIOMotorClient(MONGO_URI)
db = client["euron"]
euron_collection = db["euron_coll"]   # ✅ clear name


class EuronData(BaseModel):
    name: str
    age: int
    city: str



@app.post("/insert")
async def eurondata_insert(data: EuronData):
    result = await euron_collection.insert_one(data.dict())
    return {
        "message": "Inserted successfully",
        "id": str(result.inserted_id)
    }

def euron_helper(doc):
    doc["_id"] = str(doc["_id"])
    del doc["_id"]
    return doc

@app.get("/get")
async def get_data():
    items=[]
    cursor=euron_collection.find({})
    async for document in cursor: 
        items.append(euron_helper(document))
    return items