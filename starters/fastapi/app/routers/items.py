from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app import db

router = APIRouter(tags=["items"])
FEATURE = "items"


class ItemCreate(BaseModel):
    title: str = Field(min_length=1)
    description: str = ""


@router.get("/items")
def list_items():
    return db.rows("SELECT * FROM items ORDER BY id")


@router.get("/items/{item_id}")
def get_item(item_id: int):
    found = db.rows("SELECT * FROM items WHERE id = ?", (item_id,))
    if not found:
        raise HTTPException(404, "Item not found")
    return found[0]


@router.post("/items", status_code=201)
def create_item(body: ItemCreate):
    with db.connect() as conn:
        cur = conn.execute(
            "INSERT INTO items (title, description) VALUES (?, ?)", (body.title, body.description)
        )
        new_id = cur.lastrowid
    return db.rows("SELECT * FROM items WHERE id = ?", (new_id,))[0]
