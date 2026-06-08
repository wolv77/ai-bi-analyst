from app.core.db import engine, Base

# مهم جداً
from app.models.models import (
    Customer,
    Product,
    Sale
)

Base.metadata.create_all(bind=engine)

print("Database created successfully.")