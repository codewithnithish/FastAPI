from fastapi import Depends, FastAPI, responses
from sqlalchemy.orm import Session
from .pydantic_models.product import Product
from .config.databaseConfig import data_base_session, data_base_engine
from .database_models import product_entity

app = FastAPI()
product_entity.Base.metadata.create_all(bind=data_base_engine)

products = [
    Product(id=1,name="Laptop",price=1000,description="Good Laptop",image="",rating=4.5,category="Electronics"),
    Product(id=2,name="Mouse",price=100,description="Good Mouse",image="",rating=4.5,category="Electronics"),
    Product(id=3,name="Keyboard",price=1000,description="Good Keyboard",image="",rating=4.5,category="Electronics"),
    Product(id=4,name="Monitor",price=1000,description="Good Monitor",image="",rating=4.5,category="Electronics"),
    Product(id=5,name="Mobile",price=1000,description="Good Mobile",image="",rating=4.5,category="Electronics")
    ]


def get_db():
    db = data_base_session()
    try:
        yield db
    finally:
        db.close()


def initdb():
    with data_base_session() as data_base:
        # Check if data is already initialized
        if data_base.query(product_entity.Product).first():
            return
        for product in products:
            data_base.add(product_entity.Product(**product.model_dump()))
        data_base.commit()

# Seed Data
initdb()


@app.get("/products")
def get_product(db: Session = Depends(get_db)):
    return db.query(product_entity.Product).all()


@app.get("/product/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    db_product = db.get(product_entity.Product, id)
    if db_product is None:
        return responses.JSONResponse(status_code=404, content={"message": "Product not found"})
    return db_product

@app.post("/product")
def add_product(product: Product, db: Session = Depends(get_db)):
    new_product = product_entity.Product(**product.model_dump())
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

# delete the product by id
@app.delete("/product/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    db_product = db.get(product_entity.Product,id)
    if db_product:
        db.delete(db_product)
        db.commit()
        return {"message": "Product deleted successfully"}
    return responses.JSONResponse(status_code=404, content={"message": "Product not found"})

# update the product with new values and id 
@app.put("/product/{id}")
def update_product(id:int,updated_product:Product, db: Session = Depends(get_db)):
    db_product = db.get(product_entity.Product,id)
    if db_product:
        db_product.name = updated_product.name
        db_product.price = updated_product.price
        db_product.description = updated_product.description
        db_product.image = updated_product.image
        db_product.rating = updated_product.rating
        db_product.category = updated_product.category
        db.commit()
        db.refresh(db_product)
        return db_product
    return responses.JSONResponse(status_code=404,content={"message":"Product not found"})