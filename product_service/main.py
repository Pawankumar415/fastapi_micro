from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

product_db = {}

class Product(BaseModel):
    id:int
    name:str
    price:float
    stock:int

class ProductResponse(Product):
    pass



@app.post('/create-product')
def create_product(product:Product):
    if product.id < 0:
        raise HTTPException(status_code=422,detail="id must be greater than 0")
    if product.price <= 0:
        raise HTTPException(status_code=422, detail="price must be greater than 0")
    
    product_db[product.id] = product
    print(product_db)

    return{"message":"product addes sucessfully"}

@app.get("/get-all-products")
def get_all_products():
    products_list = [pro for pro in product_db.values()]
    return products_list