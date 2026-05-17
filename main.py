from fastapi import FastAPI, Depends
from core.database import session, engine
from models.product_model import Product
from core.database_models import Base, Product as ProductDB
from schemas.product_schema import ProductCreate,ProductResponse, ProductUpdate, ProductUpdateResponse
from sqlalchemy.orm import Session

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.get("/")
def health():
    return {
        "success":True,
        "message":"Backend is running successfully"
    }


products = [
    Product(id=1,name="Realme 16 Pro",description="Powerful mobile devie with 12GB ram",price=42000,quantity=15),
    Product(id=2,name="Realme 12 Pro",description="Powerful mobile devie with 8GB ram",price=33000,quantity=8),
    Product(id=3,name="Realme 14 Pro",description="Powerful mobile devie with 10GB ram",price=37000,quantity=10),
]

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()


def db_init():
    db = session()
    count = db.query(ProductDB).count
    if count == 0:
        for product in products:
            db.add(ProductDB(**product.model_dump()))

        db.commit()

db_init()


# Fetch data from local product list
# @app.get("/products")
# def get_all_products():
#     return products


# Fetch data from db
@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    db_products = db.query(ProductDB).all()
    return db_products

# Get single product by id from local product list
# @app.get("/product/{id}")
# def get_product_by_id(id:int):
#     for product in products:
#         if product.id == id:
#             return product
#     return "Product not found"


# Get Single product by id from db
@app.get("/product/{id}")
def get_product_by_id(id:int, db: Session= Depends(get_db)):
    db_product = db.query(ProductDB).filter(ProductDB.id == id).first()
    if db_product:
        return db_product
    
    return {"Message": "No Product Found"}


# @app.post("/product")
# def add_product(id:int, name:str, description: str, price: int, quantity: int):
#     products.append()


# Add product in local product list
# @app.post("/product")
# def add_product(product:Product):
#     for existing_product in products:
#         if existing_product.id == product.id:
#             return "Product with id already exists"
        
#     products.append(product)
#     return products


# Add product in db
@app.post("/product", response_model=ProductResponse)
def add_product(product: ProductCreate, db: Session = Depends(get_db)):

    new_product = ProductDB(
        id= product.id,
        name=product.name,
        description=product.description,
        price=product.price,
        quantity=product.quantity
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product


# My way to update
# @app.put("/product/{id}")
# def update_product_details(product:Product):
#     for existing_product in products:
#         if existing_product.id == product.id:
#             existing_product.name = product.name
#             existing_product.description = product.description
#             existing_product.price = product.price
#             existing_product.quantity = product.quantity
            
#             return product

#     return "No product found with id"


# General way to update
# Update data from local list of products
# @app.put("/product/{id}")
# def update_product(id: int, product:Product):
#     for i in range(len(products)):
#         if products[i].id == id:
#             products[i] = product
#             return {"product":products,"message": "Product updated successfully"}
    
#     return "No Product found"

# Update data from db
@app.put("/product/{id}", response_model=ProductUpdateResponse)
def update_product(id:int, product:ProductUpdate, db: Session = Depends(get_db)):
    db_product = db.query(ProductDB).filter(ProductDB.id == id).first()
    if db_product:
        db_product.id = product.id
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return db_product
    else:
        return {"message":"No product found"}
    

# Deleting product from local product list
# @app.delete("/product/{id}")
# def delete_product(id:int):
#     for i in range(len(products)):
#         if products[i].id == id:
#             del products[i]
#             return {"message":"products removed successfully","products":products}
    
#     return "Product not found"



# Delete product from db
@app.delete("/product/{id}")
def delete_product(id:int, db: Session = Depends(get_db)):
    db_product = db.query(ProductDB).filter(ProductDB.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return db.query(ProductDB).all()
    else:
        return {"message":"No product found"}