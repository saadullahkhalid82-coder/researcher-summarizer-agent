from datetime import datetime
import os

from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
DATABASE_NAME = os.getenv("DATABASE_NAME")

client = AsyncIOMotorClient(MONGO_URI)

db = client[DATABASE_NAME]

agent_logs_collection = db["agent_logs"]


async def insert_log(
    user_id: str,
    topic: str,
    facts: str,
    summary: str,
    execution_time: float,
):
    document = {
        "user_id": user_id,
        "topic": topic,
        "facts": facts,
        "summary": summary,
        "execution_time": execution_time,
        "timestamp": datetime.utcnow(),
    }

    await agent_logs_collection.insert_one(document)