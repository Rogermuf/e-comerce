from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

import models, schemas, crud
from database import SessionLocal, engine, Base

Base.metadata.create_all(bind=engine)

app = FastAPI()

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# POST /products
@app.post("/products", response_model=schemas.Product)
def create(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    return crud.create_product(db, product)

# GET /products
@app.get("/products", response_model=List[schemas.Product])
def read_all(db: Session = Depends(get_db)):
    return crud.get_products(db)

# GET /products/{id}
@app.get("/products/{id}", response_model=schemas.Product)
def read_one(id: int, db: Session = Depends(get_db)):
    product = crud.get_product(db, id)
    if not product:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return product

# PUT /products/{id}
@app.put("/products/{id}", response_model=schemas.Product)
def update(id: int, product: schemas.ProductCreate, db: Session = Depends(get_db)):
    updated = crud.update_product(db, id, product)
    if not updated:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return updated

# DELETE /products/{id}
@app.delete("/products/{id}", response_model=schemas.Product)
def delete(id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_product(db, id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return deleted

@app.get("/")
def root():
    return {"mensaje": "API funcionando"}