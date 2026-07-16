from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app import models, schemas

def create_warehouse(db: Session, warehouse_data: schemas.WarehouseCreate):
    try:
        new_warehouse = models.Warehouse(**warehouse_data.model_dump())
        db.add(new_warehouse)
        db.commit()
        db.refresh(new_warehouse)
        return new_warehouse
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

def get_warehouse_by_id(db: Session, warehouse_id: int):
    warehouse = db.query(models.Warehouse).filter(models.Warehouse.id == warehouse_id).first()
    if not warehouse:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Warehouse not found")
    return warehouse

def update_package(db: Session, package_id: int, update_data: schemas.PackageUpdate):
    package = db.query(models.Package).filter(models.Package.id == package_id).first()
    if not package:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Package not found")

    try:
        update_dict = update_data.model_dump(exclude_unset=True)
        for key, value in update_dict.items():
            setattr(package, key, value)

        db.commit()
        db.refresh(package)
        return package
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

def delete_waybill(db: Session, waybill_id: int):
    waybill = db.query(models.Waybill).filter(models.Waybill.id == waybill_id).first()
    if not waybill:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Waybill not found")

    try:
        db.delete(waybill)
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))