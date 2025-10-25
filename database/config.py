from pymongo.mongo_client import MongoClient 
from pymongo.server_api import ServerApi 
from config import settings

uri = settings.DATABASE_URL

client = MongoClient(uri, server_api=ServerApi("1"))

db = client.todo_db
collection = db["todo_data"]