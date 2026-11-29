from fastapi import FastAPI
from models import Product

app =FastAPI()


@app.get("/")
def greet():
    return "welcome"


products = [

    Product(id = 1, name = "phone", description = "smart phone", price = 837.00, quantity = 71),
    Product(id = 2, name = "books", description = "a book written by someone", price = 587.00, quantity = 72),
    Product(id = 3, name = "pen", description = "a blue ink pen ", price = 897.9, quantity = 74),
    Product(id = 4, name = "table", description = "a wodden table", price = 847.00, quantity = 94),
    Product(id = 5, name = "laptop", description = "gaming laptop", price = 817.00, quantity = 47),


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


@app.post("/product")
def add_product(product : Product):
    products.append(product)
    return product

@app.put("/product")
def update_product(id: int, product: Product):
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = product
            return "product added successfully"
    return "no product found"


@app.delete("/product")
def del_product(id: int):
    for i in range(len(products)):
        if products[i].id == id:
            del products[i]
            return "product deleted"
    return "product not found"        