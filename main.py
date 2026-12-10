from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import sessionlocal, engine
from sqlalchemy.orm import Session
import database_models

# we have to create object first
app = FastAPI()
app. add_middleware(CORSMiddleware, allow_origins=[
                    "http://localhost:3001"], allow_methods=["*"])
# connect data base
database_models.Base.metadata.create_all(bind=engine)

# we use get method to get data and this is home page


@app.get("/")
def greet():
    return "welcom to Telusko Trac !"


# because we used basemodle so we have to declare data like this like a dic
products = [Product(id=1, name="phone", description="A great phone", price=99, quantity=20),
            Product(id=2, name="laptop", description="A great laptop",
                    price=999, quantity=30),
            Product(id=3, name="pen", description="A great pen",
                    price=9, quantity=200),
            Product(id=4, name="book", description="A great book",
                    price=9.9, quantity=300)
            ]

# to start and close the db session after action


def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()

# add data to data base


def init_db():
    db = sessionlocal()
    count = db.query(database_models.Product).count
    if count == 0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))

        db.commit()


init_db()

# we created this becauuse we want to see all products


@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    db_products = db.query(database_models.Product).all()
    return db_products


@app.get("/products/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(
        database_models.Product.id == id).first()
    if db_product:
        return db_product

    return "product not found"


@app.post("/products")
def add_product(product: Product, db: Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product
    # return ("product added")


@app.put("/products/{id}")
def updated_product(id: int, product: Product, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(
        database_models.Product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return "Product updated"
    else:
        return ("Not added")


@app.delete("/products/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(
        database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return ("product deleted")
    else:
        return ("product not found")
