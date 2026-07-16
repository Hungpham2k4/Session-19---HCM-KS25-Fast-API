from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session
from app import models, schemas, service
from app.database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Supply Chain Management API")

@app.post(
    "/warehouses",
    response_model=schemas.WarehouseDetailResponse,
    status_code=status.HTTP_201_CREATED
)
def create_warehouse(warehouse: schemas.WarehouseCreate, db: Session = Depends(get_db)):
    new_warehouse = service.create_warehouse(db, warehouse)
    return new_warehouse

@app.get(
    "/warehouses/{warehouse_id}",
    response_model=schemas.WarehouseDetailResponse,
    status_code=status.HTTP_200_OK
)
def get_warehouse(warehouse_id: int, db: Session = Depends(get_db)):
    warehouse = service.get_warehouse_by_id(db, warehouse_id)
    return warehouse

@app.patch(
    "/packages/{package_id}",
    response_model=schemas.PackageInWarehouseResponse,
    status_code=status.HTTP_200_OK
)
def update_package(package_id: int, update_data: schemas.PackageUpdate, db: Session = Depends(get_db)):
    updated_package = service.update_package(db, package_id, update_data)
    return updated_package

@app.delete(
    "/waybills/{waybill_id}",
    status_code=status.HTTP_200_OK,
    response_model=dict
)
def delete_waybill(waybill_id: int, db: Session = Depends(get_db)):
    service.delete_waybill(db, waybill_id)
    return {"message": f"Waybill with id {waybill_id} deleted successfully"}