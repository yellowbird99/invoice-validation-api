# defines what data api accepts and returns

from pydantic import BaseModel, Field, ConfigDict
from decimal import Decimal
from datetime import date
from typing import Literal


class InvoiceCreate(BaseModel):
    invoice_number: str = Field(min_length=1, max_length=50)
    vendor: str = Field(min_length=1, max_length=100)
    amount: Decimal = Field(
        gt=0, max_digits=12, decimal_places=2
    )
    currency: Literal["USD", "EUR", "GBP", "CAD"]
    invoice_date: date


class InvoiceResponse(InvoiceCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)

# Pydantic automatically rejects negative 
# amounts, unsupported currencies, invalid 
# dates and missing required fields.