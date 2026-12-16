
from fastapi import APIRouter, Depends
from sqlmodel import Session

from app.crud.customer import get_all_customer_names, get_customer_info
from app.database import get_session
from app.schemas.customer import CustomerPublic
from app.services.dependencies import get_current_active_user

router = APIRouter(prefix="/customers", tags=["customers"], dependencies=[Depends(get_current_active_user)])


@router.get("/names", response_model=list[str])
def read_all_names(db: Session = Depends(get_session)):
    return get_all_customer_names(db)

@router.get("/{name}", response_model=CustomerPublic)
def read_customer_info(name: str, db: Session = Depends(get_session)):
    return get_customer_info(db, name)
    