import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Order(BaseModel):
    product_id: int
    quantity: int

orders_db = {}

@app.post("/order")
def create_order(order: Order):

    product = requests.get(f"http://product_service/products/{order.product_id}")

    if product.status_code != 200:
        raise HTTPException(status_code=404, detail="Product not found")
    
    if product["stock"] < order.quantity:
        raise HTTPException(status_code=400, detail="Insufficient stock")

    orders_db.append(order)

    return {"message": "Order created successfully"}