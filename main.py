from fastapi import FastAPI, APIRouter, HTTPException
from database.config import collection
from database.schemas import all_data
from database.models import Todo
from bson.objectid import ObjectId
from datetime import datetime

app = FastAPI()
router = APIRouter()

@router.get("/")
async def get_all_todos():
    data = collection.find({"is_deleted":False})
    return all_data(data)

@router.post("/")
async def create_todo(new_todo: Todo):
    try:
        resp = collection.insert_one(dict(new_todo))
        return {"status": 200, "id": str(resp.inserted_id)}
    except Exception as e:
        return HTTPException(status_code=500, detail="Some error occurred {e}")

@router.put("/{todo_id}")
async def update_todo(todo_id:str, updated_task: Todo):
    try: 
        id = ObjectId(todo_id)
        existing_doc = collection.find_one({"_id": id, "is_deleted": False})
        if not existing_doc:
            return HTTPException(status_code=404, detail="Todo does not exist")
        updated_task.updated_at = datetime.timestamp(datetime.now())
        resp = collection.update_one({"_id": id}, {"$set": dict(updated_task)})
        return {
            "status": 200,
            "message": "Task Update Successfully"
        }
    except Exception as e:
        return HTTPException(status_code=500, detail="Some error occured {e}")

@router.delete("/{todo_id}")
async def delete_todo(todo_id:str):
    try:
        id = ObjectId(todo_id)
        existing_doc = collection.find_one({"_id": id, "is_deleted": False})
        if not existing_doc:
            return HTTPException(status_code=404, detail="Todo does not exist")
        resp = collection.update_one({"_id": id}, {"$set":{ "is_deleted": True}})
        return {
            "status": 200,
            "message": "Task Deleted Successfully"
        }

    except Exception as e:
        return HTTPException(status_code=500, detail="Some error occured {e}")




app.include_router(router)



# @app.get("/")
# async def homepage():
#     return {"message": "Hello World"}
