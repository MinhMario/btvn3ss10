from models import InventoryModel
from schemas import InventoryCreate
from sqlalchemy.orm import Session


def create_inventory(inventory: InventoryCreate, db: Session):
    found = db.query(InventoryModel).filter(
        InventoryModel.warehouse_code == inventory.warehouse_code
    ).first()

    if found is not None:
        return None

    new_inventory = InventoryModel(
        warehouse_code=inventory.warehouse_code,
        location=inventory.location
    )
    db.add(new_inventory)
    db.commit()
    db.refresh(new_inventory)
    return new_inventory


def show_all(db: Session):
    return db.query(InventoryModel).all()
