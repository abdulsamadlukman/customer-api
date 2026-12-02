from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from db import SessionLocal, engine, Base
from models import Customer
from schemas import CustomerOut, CustomerCreate

# Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/customers", response_model=List[CustomerOut])
def get_all_customers(db: Session = Depends(get_db)):
    return db.query(Customer).all()

@app.get("/customers/{customer_id}", response_model=CustomerOut)
def get_customers(customer_id: int, db: Session = Depends(get_db)):
    product = db.query(Customer).filter(Customer.id == customer_id).first()
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@app.post("/customers", response_model=CustomerOut, status_code = status.HTTP_201_CREATED)
def add_customers(customer: CustomerCreate, db: Session = Depends(get_db)):
    new_customer = Customer(
        name = customer.name,
        email = customer.email,
        phone = customer.phone,
        city = customer.city
    )
    db.add(new_customer)
    db.commit()
    db.refresh(new_customer)
    return new_customer
   

