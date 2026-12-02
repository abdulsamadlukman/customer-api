from sqlalchemy import Column, Integer, String, DECIMAL, Text, TIMESTAMP
from sqlalchemy.sql import func
from db import  Base

class Customer(Base):
    __tablename__ = "customer"

    id          = Column(Integer, primary_key=True, index=True)
    name        = Column(String(100), nullable=False)
    email       = Column(String(100), nullable=False)
    phone       = Column(String(100), nullable=True)
    city        = Column(String(100), nullable=True)

if __name__ == "__main__":
    from db import engine
    Base.metadata.create_all(bind=engine)
    print("Tables created.")