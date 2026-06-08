from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    ForeignKey
)

from app.core.db import Base


class Customer(Base):
    __tablename__ = "customers"

    customer_id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    city = Column(String)
    signup_date = Column(String)


class Product(Base):
    __tablename__ = "products"

    product_id = Column(Integer, primary_key=True)
    product_name = Column(String, nullable=False)
    category = Column(String)
    price = Column(Float)


class Sale(Base):
    __tablename__ = "sales"

    sale_id = Column(Integer, primary_key=True)

    product_id = Column(
        Integer,
        ForeignKey("products.product_id")
    )

    customer_id = Column(
        Integer,
        ForeignKey("customers.customer_id")
    )

    quantity = Column(Integer)
    revenue = Column(Float)
    sale_date = Column(String)