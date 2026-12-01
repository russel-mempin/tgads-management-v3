from enum import Enum


class SizeUnit(str, Enum):
    METER = "meter"
    INCHES = "in."
    FEET = "ft."
    CENTIMETER = "cm."
    MILLIMETER = "mm."
    
    
class UserRoles(str, Enum):
    ADMIN = "Admin"
    USER = "User"
    OWNER = "Owner"
    

class PriceUnit(str, Enum):
    PCS = "pcs"
    SQIN = "sqin"
    SQFT = "sqft"
    SQM = "sqm"


class PricingStrategy(str, Enum):
    AREA = "Area"
    BY_PIECE = "By Piece"
    FIXED = "Fixed"

    
class PaymentStatus(str, Enum):
    UNPAID = "Unpaid"
    PARTIAL = "Partial"
    FULLY_PAID = "Fully Paid"
    CREDIT = "Credit"
    REFUNDED = "Refunded"
    OVERCHARGED = "Overcharged"
    
    
class JobStatus(str, Enum):
    PENDING = "Pending"
    FOR_LAYOUT = "For Layout"
    FOR_APPROVAL = "For Approval"
    FOR_PRINTING = "For Printing"
    FOR_PICKUP = "For Pickup"
    RELEASED = "Released"
    CANCELLED = "Cancelled"
    
    
class TransactionSource(str, Enum):
    PAYMENT = "payment" # Income
    BANK_INTEREST = "bank_interest" # Income
    EXPENSE = "expense" # Expense
    MISC_SALE = "misc_sale" # Income
    TRANSFER_SOURCE = "transfer_source" # Transfer
    TRANSFER_DESTINATION = "transfer_destination" # Transfer
    ARCHIVE = "archive" 
    UNARCHIVE = "unarchive"
    REVERSAL = "reversal" # For reversing a transaction, can be used for both income and expense
    REFUND = "refund" # Expense
    

class ExpenseCategory(str, Enum):
    FOOD = "Food"
    MAINTENANCE = "Maintenance"
    UTILITIES = "Utilities"
    TRANSPORTATION = "Transportation"
    SUPPLIES = "Supplies"
    PAYROLL = "Payroll"
    BENEFITS = "Benefits"
    PRODUCTION = "Production"
    MISCELLANEOUS = "Miscellaneous"
    EQUIPMENT = "Equipment"
    

class AccountType(str, Enum):
    CASH_ON_HAND = "Cash"
    BANK = "Bank"
    EWALLET = "E-Wallet"
    

class ReviewEntityType(str, Enum):
    JOB_ORDER = "Job Order"
    JOB_ITEM = "Job Item"
    PAYMENT = "Payment"
    EXPENSE = "Expense"
    MISC_SALE = "Misc Sale"
    

class ReasonCategory(str, Enum):
    PRICING_DISCREPANCY = "Pricing Discrepancy"
    MISSING_DATA = "Missing Data"
    STATUS_ISSUE = "Status Issue"
    NEEDS_VERIFICATION = "Needs Verification"
    EDIT_REQUIRES_APPROVAL = "Needs Approval"
    
    
class DatePeriod(str, Enum):
    TODAY = "today"
    THIS_WEEK = "this_week"
    THIS_MONTH = "this_month"
    LAST_MONTH = "last_month"
    THIS_YEAR = "this_year"
    ALL = "all"


class Receipts(str, Enum):
    BILLING_STATEMENT = "Billing Statement"
    SERVICE_INVOICE = "Service Invoice"
    NO_RECEIPT = "No Receipt"