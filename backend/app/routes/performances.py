from datetime import date

from fastapi import APIRouter, Depends
from sqlmodel import Session

from app.crud.newperformance import get_daily_performance, get_monthly_performance
from app.crud.performance import (
    get_monthly_performance_list,
)
from app.database import get_session
from app.schemas.performance import (
    DailyPerformance,
    MonthlyPerformance,
    MonthlyPerformanceList,
)
from app.services.dependencies import get_current_active_user

router = APIRouter(prefix="/performances", tags=["performances"], dependencies=[Depends(get_current_active_user)])

@router.get("/daily/{target_date}", response_model=DailyPerformance)
def read_daily_performance(target_date: date, db: Session = Depends(get_session)):
    return get_daily_performance(db, target_date)


@router.get("/{year}", response_model=list[MonthlyPerformanceList])
def read_monthly_performance_list(year: int, db: Session = Depends(get_session)):
    return get_monthly_performance_list(db, year)


@router.get("/{year}/{month}", response_model=MonthlyPerformance)
def read_month_performance(year: int, month: int, db: Session = Depends(get_session)):
    return get_monthly_performance(db, year, month)