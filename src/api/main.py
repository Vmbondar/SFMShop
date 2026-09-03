from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel
from contextlib import asynccontextmanager
from src.models.product import Product
from src.models.user import User
from src.models.order import Order
from src.database.connection import connect_to_db, get_all_products, get_product_by_id, get_user_by_id, create_order, update_product, delete_product

conn = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    global conn
    conn = connect_to_db()
    yield
    if conn:
        conn.close()

app = FastAPI(lifespan=lifespan)


class OrderCreate(BaseModel):

    user_id : int
    product_id : int
    quantity : int


class UserCreate(BaseModel):

    name : str
    email : str


class ProductUpdate(BaseModel):
    name: str
    price: float
    quantity: int


@app.get('/products')
def get_products(limit: int = 10, offset: int = 0):
    try:
        result = []
        products = get_all_products(conn)
        for product in products:
            p = Product(product[1], product[2], product[3])
            p.id = product[0]
            result.append(p.__dict__)
        total = len(result)
        paginated = result[offset:offset + limit]
        return {"total": total, "limit": limit, "offset": offset, "products": paginated}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))    


@app.get('/products/{product_id}')
def get_product(product_id: int):
    try:
        product_by_id = get_product_by_id(conn, product_id)
        if not product_by_id:
            raise HTTPException(status_code=404, detail="Товар не найден")
        return product_by_id
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    

@app.put('/products/{product_id}')
def update_product_endpoint(product_id: int, product: ProductUpdate):
    try:
        updated_product = update_product(conn, product_id, product.name, product.price, product.quantity)
        if not updated_product:
            raise HTTPException(status_code=404, detail="Товар не найден")
        return {"id": product_id, "message": "Товар обновлён"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.delete('/products/{product_id}')
def delete_product_endpoint(product_id: int):
    try:
        deleted_product = delete_product(conn, product_id)
        if not deleted_product:
            raise HTTPException(status_code=404, detail="Товар не найден")
        return {"message": f"Товар {product_id} удален"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post('/orders', status_code=201)
def create_order_endpoint(order:OrderCreate):
    try:
        user_by_id=get_user_by_id(conn, order.user_id)
        if not user_by_id:
            raise HTTPException(status_code=404, detail="Пользователь не найден")

        product_by_id=get_product_by_id(conn, order.product_id)
        if not product_by_id:
            raise HTTPException(status_code=404, detail="Товар не найден")
        
        user=User(user_by_id['name'], user_by_id['email'])
        product=Product(product_by_id['name'], product_by_id['price'], order.quantity)

        new_order=Order(user, [product])
        total = new_order.calculate_total()

        create_order(conn, order.user_id, total)
        return {
            "user_id": order.user_id, 
            "product_id": order.product_id, 
            "total": total, 
            "message": "Заказ создан"
            }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


def test_api():
    with TestClient(app) as client:

        response = client.get("/products")
        assert response.status_code == 200
        print("GET /products:", response.status_code)

        response = client.get("/products/1")
        assert response.status_code == 200
        print("GET /products/1:", response.status_code)

        response = client.post("/orders", json={"user_id": 1, "product_id": 1, "quantity": 1})
        assert response.status_code == 201
        print("POST /orders:", response.status_code)

        response = client.put("/products/1", json={"name": "Ноутбук обновлённый", "price": 55000, "quantity": 5})
        assert response.status_code == 200
        print("PUT /products/1:", response.status_code)

        response = client.delete("/products/5")
        print("DELETE /products/5:", response.status_code, response.json())
        assert response.status_code == 200
        print("DELETE /products/1:", response.status_code)


if __name__ == "__main__":
    test_api()