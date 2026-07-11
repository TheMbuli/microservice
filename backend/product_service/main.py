from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Product(BaseModel):
    id: int
    name: str
    price: float
    stock: int 

products_db = {}

@app.post("/products")
def create_product(product: Product):
    if product.id in products_db:
        raise HTTPException(status_code=400, detail="Product ID already exists")
    products_db[product.id] = product
    return {"message": "Product created successfully"}

@app.get("/products/{product_id}")
def get_product(product_id: int):
    if product_id not in products_db:
        raise HTTPException(status_code=404, detail="Product not found")
    return products_db[product_id]