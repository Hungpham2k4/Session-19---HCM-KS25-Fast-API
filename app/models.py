from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Warehouse(Base):
    __tablename__ = "warehouses"
    id = Column(Integer, primary_key=True, autoincrement=True)
    warehouse_name = Column(String, nullable=False)
    localtion = Column(String, nullable=False)

    packages = relationship("Package", back_populates="warehouse")

class Package(Base):
    __tablename__ = "packages"
    id = Column(Integer, primary_key=True, autoincrement=False)
    package_code = Column(String, nullable=False, unique=True)
    weight = Column(Float, nullable=False)
    warehouse_id = Column(Integer, ForeignKey("warehouses.id"))
    # Mối quan hệ: Kiện hàng thuộc về Một Nhà kho duy nhất (warehouse) và sở hữu duy nhất Một Vận đơn chi tiết (waybill) 1 - 1 .
    warehouse = relationship("Warehouse", back_populates="packages")
    waybill = relationship("Waybill", back_populates="package", uselist=False, cascade="all, delete-orphan")
    
class Waybill(Base):
    __tablename__ = "waybills"
    id = Column(Integer, primary_key=True, autoincrement=True)
    tracking_number = Column(String, nullable=False, unique=True)
    shipping_status = Column(String, nullable=False)
    
    # Khóa ngoại 
    package_id = Column(Integer, ForeignKey("packages.id"), unique=True)
    
    # Mối quan hệ: Tương ứng quan hệ 1-1 với thực thể Kiện hàng (package) 
    package = relationship("Package", back_populates="waybill", uselist=False, cascade="all, delete-orphan")