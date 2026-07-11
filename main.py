from fastapi import FastAPI
from app.database import Base, engine
from app.models.product import ProductModel
from app.routers.product import router as product_router

# Lệnh giúp SQLAlchemy quét Model và tự tạo bảng 'products' vào MySQL
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Hệ thống Quản lý Sản phẩm API")

# Gắn router sản phẩm vào hệ thống
app.include_router(product_router)

@app.get("/")
def root():
    return {"message": "API Quan ly san pham dang chay on dinh!"}
