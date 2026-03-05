from motor.motor_asyncio import AsyncIOMotorClient
from app.core.config import settings

client = AsyncIOMotorClient(settings.MONGO_URL)

db = client["retail_analytics"]

inventory_collection = db["inventory_snapshots"]

sales_summary_collection = db["daily_sales_summary"]

kpi_cache_collection = db["kpi_cache"]