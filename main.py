from fastapi import Depends, FastAPI
from models import Product
from config import session, engine
import database_models
from sqlalchemy.orm import Session


app =FastAPI()

database_models.Base.metadata.create_all(bind = engine)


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


def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db = session()
    count = db.query(database_models.Product).count

    if count == 0:            
        for product in products:
            db.add(database_models.Product(**product.model_dump()))

        db.commit()

init_db()


# get all products
@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    
    db_products = db.query(database_models.Product).all()
    return db_products


# get product by id 
@app.get("/product/{id}")
def get_product_by_id(id : int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        return db_product

    return "product not found"



@app.post("/product")
def add_product(product : Product, db: Session = Depends(get_db)):

    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product



@app.put("/product/{id}")
def update_product(id: int, product: Product, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price  = product.price
        db_product.quantity - product.quantity
        db.commit()
        return "product updated"

    else:    
        return "no product found"


@app.delete("/product/{id}")
def del_product(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
    else:
        return "product not found"        