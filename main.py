from fastapi import FastAPI
from models import product

app =FastAPI()


@app.get("/")
def greet():
    return "welcome"


products = [

    product(id = 1, name = "phone", description = "smart phone", price = 837.00, quantity = 71),
    product(id = 2, name = "books", description = "a book written by someone", price = 587.00, quantity = 72),
    product(id = 3, name = "pen", description = "a blue ink pen ", price = 897.9, quantity = 74),
    product(id = 4, name = "table", description = "a wodden table", price = 847.00, quantity = 94),
    product(id = 5, name = "laptop", description = "gaming laptop", price = 817.00, quantity = 47),


]


@app.get("/products")
def get_all_products():
    return products

@app.get("/product/{id}")
def get_product_by_id(id : int):
    for product in products:
        if product.id == id:
            return product

    return "products not found"
