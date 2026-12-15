from fastapi import FastAPI ,HTTPException
from pydantic import BaseModel
from product import products

from model import (
    create_tables,
    save_order,
    get_orders
)
app = FastAPI(
    title="Grocery Store API",
    description="API for managing grocery store orders",
    version="1.0.0",
)

create_tables()


class Order(BaseModel):
    product_id: int
    quantity: int


@app.get("/")
def home():
    return {"message": "Grocery API Running"}


@app.get("/products")
def all_products():
    return products


@app.post("/order")
def place_order(data: Order):

    if data.quantity <= 0:
        raise HTTPException(400, "Quantity must be positive")

    product = next(
        (p for p in products if p["id"] == data.product_id),
        None
    )

    if product is None:
        raise HTTPException(404, "Product not found")

    if data.quantity > product["stock"]:
        raise HTTPException(400, "Not enough stock")

    total = product["price"] * data.quantity

    product["stock"] -= data.quantity

    save_order(
        product["name"],
        data.quantity,
        total
    )

    return {
        "message": "Order placed successfully",
        "product": product["name"],
        "quantity": data.quantity,
        "total": total
    }

@app.get("/orders")
def order_history():

    orders = get_orders()

    return [
        {
            "id": row[0],
            "product": row[1],
            "quantity": row[2],
            "total": row[3]
        }
        for row in orders
    ]