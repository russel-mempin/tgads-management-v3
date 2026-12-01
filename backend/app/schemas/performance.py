from datetime import datetime
from decimal import Decimal

from sqlmodel import SQLModel

from app.schemas.expense import ExpensePublic
from app.schemas.misc_sale import MiscSalePublic
from app.schemas.transaction import TransactionPublic


class CustomerPerformance(SQLModel):
    name: str | None
    order_quantity: int
    sales: Decimal
    balance: Decimal
    last_order: datetime
    sales_percentage: float


class ServicePerformance(SQLModel):
    full_service_name: str
    order_quantity: int
    material_consumed_in_sqft: Decimal
    sales: Decimal
    sales_percentage: float


class JobOrderSales(SQLModel):
    jo_number: int
    customer_name: str | None
    date_received: datetime
    total_due: Decimal
    total_paid: Decimal
    balance: Decimal


class PerAccountCollections(SQLModel):
    account_name: str
    beginning_balance: Decimal
    collections: Decimal
    deductions: Decimal
    transfer_in: Decimal
    transfer_out: Decimal
    ending_balance: Decimal


class PerformanceBase(SQLModel):
    collected: Decimal # Sum of collections for the month. (Money on account)
    expenses: Decimal # Sum of expenses for the month
    net: Decimal # Collected - expenses
    sales: Decimal # Total sales regardless of payment status of the job order
    receivables: Decimal # Total of receivables until the end of the month


class MonthlyPerformanceList(PerformanceBase):
    month: int


class MonthlyPerformance(MonthlyPerformanceList):
    snapshots_of_accounts: list[PerAccountCollections]# Snapshots of all accounts at the end of the month
    collected_list: list[TransactionPublic]
    customer_performances: list[CustomerPerformance] # Top customers for the month based on sales
    service_performances: list[ServicePerformance] # Top products for the month based on sales
    job_order_sales: list[JobOrderSales] # List of job orders for the month with their payment data
    miscellaneous_sales_list: list[MiscSalePublic] # List of miscellaneous sales for the month
    expenses_list: list[ExpensePublic] # List of expenses for the month


class DailyPerformance(PerformanceBase):
    date: datetime
    snapshots_of_accounts: list[PerAccountCollections]# Snapshots of all accounts at the end of the day
    collected_list: list[TransactionPublic]
    job_order_sales: list[JobOrderSales] # List of job orders for the day with their payment data
    miscellaneous_sales_list: list[MiscSalePublic] # List of miscellaneous sales for the day
    expenses_list: list[ExpensePublic] # List of expenses for the day
