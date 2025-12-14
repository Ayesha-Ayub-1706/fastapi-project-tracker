from fastapi import FastAPI
from models import Product
from database import session, engine
import database_models


app = FastAPI()

database_models.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return "Welcome to trac"

products =[
    Product(id=1, name="phone", description="A smart phone", price=699.99, quantity=50),
    Product(id=2, name="Laptop", description="A Powerful Laptop", price=999.99, quantity=30),
    Product(id=3, name="Pen", description="A Blue ink pen", price=1.99, quantity=100),
    Product(id=4, name="Table", description="A wooden table", price=199.99, quantity=20)
]

@app.get("/product")
def get_all_products():
    db=session()
    db.query()
    return products


@app.get("/product/{id}")
def get_product_by_id(id: int):
    for pro in products:
        if pro.id == id:
            return pro
        
    return "Product not found"

@app.post("/ product")
def add_product(product: Product):
    products.append(product)
    return product

@app.put("/product")
def update_product(id: int, product:Product):
    for i in range(len(products)):
        if products[i].id==id:
            products[i]= product
            return "Product added succesfully"
        
    return "No product found"


@app.delete("/product")
def delete_product(id: int):
    for i in range(len(products)):
        if products[i].id == id:
            del products[i]
            return "Product Deleted"
        
    return "Product not found"
