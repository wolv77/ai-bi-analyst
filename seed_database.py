from sqlalchemy.orm import Session

from app.core.db import SessionLocal
from app.models.models import Customer, Product, Sale


db: Session = SessionLocal()

# تنظيف البيانات القديمة
db.query(Sale).delete()
db.query(Product).delete()
db.query(Customer).delete()

# Customers
customers = [
    Customer(
        customer_id=1,
        name="Ahmed",
        city="Cairo",
        signup_date="2025-01-10"
    ),
    Customer(
        customer_id=2,
        name="Sara",
        city="Alexandria",
        signup_date="2025-02-15"
    ),
    Customer(
        customer_id=3,
        name="Mohamed",
        city="Giza",
        signup_date="2025-03-01"
    )
]

# Products
products = [
    Product(
        product_id=1,
        product_name="Laptop",
        category="Electronics",
        price=1000
    ),
    Product(
        product_id=2,
        product_name="Phone",
        category="Electronics",
        price=500
    ),
    Product(
        product_id=3,
        product_name="Headphones",
        category="Accessories",
        price=100
    )
]

# Sales
sales = [
    Sale(
        sale_id=1,
        product_id=1,
        customer_id=1,
        quantity=2,
        revenue=2000,
        sale_date="2025-05-01"
    ),
    Sale(
        sale_id=2,
        product_id=2,
        customer_id=2,
        quantity=5,
        revenue=2500,
        sale_date="2025-05-02"
    ),
    Sale(
        sale_id=3,
        product_id=3,
        customer_id=3,
        quantity=10,
        revenue=1000,
        sale_date="2025-05-03"
    )
]

db.add_all(customers)
db.add_all(products)
db.add_all(sales)

db.commit()
db.close()

print("Demo data inserted successfully.")