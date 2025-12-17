import json
from fastapi import FastAPI, HTTPException
from pathlib import Path
from typing import Optional, Dict

from pydantic import BaseModel

app = FastAPI(title="Items API", version="1.0.0")



DB_PATH = Path("db/shopping_list.json")

class Item(BaseModel):
    name: str
    quantity: int


def load_database()->Dict | list:
    try:
        with open(DB_PATH, "r") as f:
            if not DB_PATH.exists():
                data = []
                return data
            return json.load(f)
    except json.JSONDecodeError:
        raise ValueError("Database file is not valid JSON.")


def save_database(data: Dict) -> None:
    with open(DB_PATH, "w") as f:
        json.dump(data, f, indent=2)



@app.get("/items/")
async def list_items()->list:
    data = load_database()
    return data

@app.post("/items/")
async def create_item(item:Item)->dict:
    data = load_database()
    dict_item = item.dict()
    if data:
        dict_item["id"] = len(data) + 1
    else:
        dict_item["id"] =  1
    data.append(dict_item)
    save_database(data)
    return {"item":item}

@app.get("/backup/")
def get_backup():
    pass
@app.get("/backup/save/")
def save_backup():
    pass






if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000 , reload=True)


