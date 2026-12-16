from fastapi import HTTPException
from sqlalchemy import func
from sqlmodel import Session, select

from app.models import Customer


def get_all_customer_names(db: Session, offset: int = 0, limit: int = 100) -> list[str]:
    return db.exec(select(Customer.name).order_by(Customer.name)).all()


def get_customer_info(db: Session, name: str) -> Customer:
    customer = db.exec(
        select(Customer).where(func.lower(Customer.name) == name.lower())
    ).first()
    if not customer:
        raise HTTPException(status_code=404, detail=f"Customer named {name} not found.")
    return customer
