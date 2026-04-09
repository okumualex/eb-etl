import strawberry
from typing import List, Optional
from .db import Base
from sqlalchemy import Column, Integer, String,text


class Product(Base):
    __tablename__ = "products"
    __table_args__ = {"schema": "easybuy"}

    id = Column(Integer, primary_key=True, autoincrement=True)
    product_name = Column(String)
    plan_type = Column(String)
    areas = Column(String)
    down_payment = Column(Integer, nullable=True)
    daily_payment = Column(Integer, nullable=True)
    payment_period_days = Column(Integer, nullable=True)
    total_cost_of_ownership = Column(Integer, nullable=True)
    upfront_1_month = Column(Integer, nullable=True)
    upfront_3_months = Column(Integer, nullable=True)
    upfront_6_months = Column(Integer, nullable=True)
    upfront_9_months = Column(Integer, nullable=True)
    upfront_12_months = Column(Integer, nullable=True)
    light_days_after_deposit = Column(Integer, nullable=True)

@strawberry.type
class ProductType:
    id: int
    product_name: str
    plan_type: str
    areas: str
    down_payment: Optional[int]
    daily_payment: Optional[int]
    payment_period_days: Optional[int]
    total_cost_of_ownership: Optional[int]
    upfront_1_month: Optional[int]
    upfront_3_months: Optional[int]
    upfront_6_months: Optional[int]
    upfront_9_months: Optional[int]
    upfront_12_months: Optional[int]
    light_days_after_deposit: Optional[int]

@strawberry.type
class Query:
    @strawberry.field
    def products(self, info: strawberry.Info) -> List[ProductType]:
        db = info.context["db"]
        products = db.execute(text("SELECT * FROM easybuy.products")).fetchall()

        return products
    
    @strawberry.field
    def product(self, info: strawberry.Info, id: int) -> Optional[ProductType]:
        db = info.context["db"]
        product = db.execute(text("SELECT * FROM easybuy.products WHERE id = :id"), {"id": id}).fetchone()

        return product
    
    @strawberry.field
    def product_by_name(self, info: strawberry.Info, name: str) -> Optional[ProductType]:
        db = info.context["db"]
        product = db.execute(text("SELECT * FROM easybuy.products WHERE product_name = :name"), {"name": name}).fetchone()

        return product