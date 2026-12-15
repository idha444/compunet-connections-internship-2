
from fastapi import FastAPI, HTTPException
from database import redis_client, check_redis_connection
from schemas import Product
import json

app = FastAPI(
    title="Product Inventory Management API",
    description="Manage products using FastAPI and Redis",
    version="1.0.0"
)

@app.get("/")
def home():
    return {"message": "Product Inventory API is running"}

@app.get("/redis-test")
def redis_test():
    if check_redis_connection():
        return {"message": "Redis connected successfully"}
    raise HTTPException(status_code=503, detail="Redis connection failed")


# CREATE - Add a product
@app.post("/products/{product_id}")
def create_product(product_id: str, product: Product):
    key = f"product:{product_id}"

    if redis_client.exists(key):
        raise HTTPException(status_code=409, detail="Product already exists")

    redis_client.set(key, product.model_dump_json())

    return {
        "message": "Product created successfully",
        "product_id": product_id,
        "product": product
    }


# READ - Get all products
@app.get("/products")
def get_all_products():
    products = []

    for key in redis_client.scan_iter("product:*"):
        product_data = redis_client.get(key)

        products.append({
            "product_id": key.split(":", 1)[1],
            "product": json.loads(product_data)
        })

    return {"products": products}


# READ - Get one product
@app.get("/products/{product_id}")
def get_product(product_id: str):
    key = f"product:{product_id}"
    product_data = redis_client.get(key)

    if product_data is None:
        raise HTTPException(status_code=404, detail="Product not found")

    return {
        "product_id": product_id,
        "product": json.loads(product_data)
    }


# UPDATE - Update a product
@app.put("/products/{product_id}")
def update_product(product_id: str, product: Product):
    key = f"product:{product_id}"

    if not redis_client.exists(key):
        raise HTTPException(status_code=404, detail="Product not found")

    redis_client.set(key, product.model_dump_json())

    return {
        "message": "Product updated successfully",
        "product_id": product_id,
        "product": product
    }


# DELETE - Delete a product
@app.delete("/products/{product_id}")
def delete_product(product_id: str):
    key = f"product:{product_id}"

    deleted = redis_client.delete(key)

    if deleted == 0:
        raise HTTPException(status_code=404, detail="Product not found")

    return {
        "message": "Product deleted successfully",
        "product_id": product_id
    }
