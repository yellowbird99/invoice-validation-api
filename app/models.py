# defines how invoices are stored in the database

from sqlalchemy import Column, Integer, String, Numeric, Date
from app.database import Base


class Invoice(Base):
    __tablename__ = "invoices"

    id = Column(Integer, primary_key=True)
    invoice_number = Column(String, unique=True, nullable=False)
    vendor = Column(String, nullable=False)
    amount = Column(Numeric(12, 2), nullable=False)
    currency = Column(String(3), nullable=False)
    invoice_date = Column(Date, nullable=False)
