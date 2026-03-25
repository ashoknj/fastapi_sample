from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="Sample API", version="1.0.0")

# In-memory store
items: dict[int, dict] = {1: {"name": "Sample Item", "description": "This is a sample item.", "price": 9.99},2: {"name": "Another Item", "description": "This is another sample item.", "price": 19.99}}
next_id = 3 


# --- Models ---

class Item(BaseModel):
    name: str
    description: Optional[str] = None
    price: float


class ItemResponse(Item):
    id: int


# --- Routes ---

@app.get("/")
def root():
    return {"message": "Welcome to the Sample FastAPI!"}


@app.get("/items", response_model=list[ItemResponse])
def list_items():
    return [{"id": k, **v} for k, v in items.items()]


@app.get("/items/{item_id}", response_model=ItemResponse)
def get_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"id": item_id, **items[item_id]}


@app.post("/items", response_model=ItemResponse, status_code=201)
def create_item(item: Item):
    global next_id
    items[next_id] = item.model_dump()
    response = {"id": next_id, **items[next_id]}
    next_id += 1
    return response


@app.put("/items/{item_id}", response_model=ItemResponse)
def update_item(item_id: int, item: Item):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    items[item_id] = item.model_dump()
    return {"id": item_id, **items[item_id]}


@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    del items[item_id]
    return {"message": f"Item {item_id} deleted"}
