from fastapi import APIRouter,Query
from pydantic import BaseModel
from pathlib import Path
from typing import Optional, Annotated
router = APIRouter()

# @router.post("/", response_model=FileUploadResponse)
# async def upload_file(file: UploadFile = File(...)):
#     file_id=str(uuid.uuid4())
#     filename = file.filename or "unknown.csv"

class Item(BaseModel):
    name: str
    price: float
    in_stock: bool = True

fake_db = {
    1: {"name": "Laptop", "price": 1000, "in_stock": True},
    2: {"name": "Phone", "price": 500, "in_stock": False},
}

@router.put("/items/{item_id}")
async def update_item(
    item_id: Annotated[int, Path(gt=0, description="Item ID")],
    item: Item,
    q: Annotated[
        Optional[str],
        Query(
            max_length=50,
            pattern="^[a-zA-Z0-9 ]+$",
            description="Search query"
        )
    ] = None
):
    if item_id not in fake_db:
        return {"error": "Item not found"}

    fake_db[item_id] = item.dict()

    response = {
        "item_id": item_id,
        "updated_item": fake_db[item_id]
    }

    if q:
        response["q"] = q

    return response