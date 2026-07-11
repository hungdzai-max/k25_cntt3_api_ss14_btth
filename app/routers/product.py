from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.product import ProductCreate, ProductResponse
import app.services.product as service

router = APIRouter(prefix="/products", tags=["Products"])

# API 1: Lấy danh sách sản phẩm
@router.get("/", response_model=list[ProductResponse])
def read_products(db: Session = Depends(get_db)):
    return service.get_all_products(db)

# API 2: Lấy chi tiết sản phẩm
@router.get("/{product_id}", response_model=ProductResponse)
def read_product(product_id: int, db: Session = Depends(get_db)):
    db_product = service.get_product_by_id(db, product_id)
    if not db_product:
        raise HTTPException(status_code=404, detail="Khong tim thay san pham!")
    return db_product

# API 3: Thêm sản phẩm mới
@router.post("/", response_model=ProductResponse)
def create_new_product(product: ProductCreate, db: Session = Depends(get_db)):
    return service.create_product(db, product)

# API 4: Cập nhật sản phẩm
@router.put("/{product_id}", response_model=ProductResponse)
def update_existing_product(product_id: int, product: ProductCreate, db: Session = Depends(get_db)):
    updated_product = service.update_product(db, product_id, product)
    if not updated_product:
        raise HTTPException(status_code=404, detail="Khong tim thay san pham de cap nhat!")
    return updated_product

# API 5: Xóa sản phẩm
@router.delete("/{product_id}")
def delete_existing_product(product_id: int, db: Session = Depends(get_db)):
    success = service.delete_product(db, product_id)
    if not success:
        raise HTTPException(status_code=404, detail="Khong tim thay san pham de xoa!")
    return {"message": "Xoa san pham thanh cong!"}
