from fastapi import FastAPI
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app.models import Invoice
from app.schemas import InvoiceCreate, InvoiceResponse
from app import services

# Initialize the database tables
Base.metadata.create_all(bind = engine)

# Initialize FastAPI application
app = FastAPI(
    title = "Invoice Validation API",
    description = "Financial invoice ingestion and validation service",
    version = "1.0.0"
    
)

#check application availability/responsiveness
#operational feature
@app.get("/health")
def health_check():
    return {"status":"healthy"} # application responsiveness

# validate and create a new invoice
@app.post("/invoices", 
          response_model=InvoiceResponse,
          status_code=201)

def create_invoice(
    invoice: InvoiceCreate,
    db : Session = Depends(get_db)
):
    return services.create_invoice(db, invoice)


# retrieve all invoices
@app.get(
    "/invoices",
    response_model = list[InvoiceResponse]
)
def get_invoices(db: Session =  Depends(get_db)):
    return services.get_invoices(db)

# retieve an invoice by ID
@app.get("/invoices/{invoice_id}", 
    response_model = InvoiceResponse
)
def get_invoice(
    invoice_id:int,
    db: Session =  Depends(get_db)
):
    return services.get_invoice(db, invoice_id)

