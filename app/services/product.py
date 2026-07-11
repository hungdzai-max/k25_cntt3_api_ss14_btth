from sqlalchemy.orm import Session
from app.models.product import ProductModel
from app.schemas.product import ProductCreate

# 1. Lấy danh sách sản phẩm
def get_all_products(db: Session):
    return db.query(ProductModel).all()

# 2. Lấy chi tiết sản phẩm theo id
def get_product_by_id(db: Session, product_id: int):
    return db.query(ProductModel).filter(ProductModel.id == product_id).first()

# 3. Thêm sản phẩm mới
def create_product(db: Session, product_data: ProductCreate):
    db_product = ProductModel(
        name=product_data.name,
        price=product_data.price
    )
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

# 4. Cập nhật thông tin sản phẩm
def update_product(db: Session, product_id: int, product_data: ProductCreate):
    db_product = get_product_by_id(db, product_id)
    if not db_product:
        return None
    db_product.name = product_data.name
    db_product.price = product_data.price
    db.commit()
    db.refresh(db_product)
    return db_product

# 5. Xóa sản phẩm
def delete_product(db: Session, product_id: int):
    db_product = get_product_by_id(db, product_id)
    if not db_product:
        return False
    db.delete(db_product)
    db.commit()
    return True
