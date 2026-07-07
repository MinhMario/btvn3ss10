from fastapi import FastAPI, HTTPException, status, Depends
from sqlalchemy.orm import Session
from typing import List

from database import Base, engine, LocalSession
from schemas import InventoryCreate, InventoryResponse
from userservice import create_inventory, show_all

app = FastAPI()

Base.metadata.create_all(bind=engine)


def get_db():
    db = LocalSession()
    try:
        yield db
    finally:
        db.close()


@app.post("/inventories", response_model=InventoryResponse, status_code=status.HTTP_201_CREATED)
def add_inventory(inventory: InventoryCreate, db: Session = Depends(get_db)):
    new_inventory = create_inventory(inventory, db)
    if new_inventory is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã kho vận đã tồn tại trên hệ thống, không thể tạo trùng"
        )
    return new_inventory


@app.get("/inventories", response_model=List[InventoryResponse], status_code=status.HTTP_200_OK)
def get_all_inventories(db: Session = Depends(get_db)):
    return show_all(db)
