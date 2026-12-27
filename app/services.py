from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException
from app.models import Invoice
from app.schemas import InvoiceCreate

# validate and store a new invoice
def create_invoice(db: Session, invoice: InvoiceCreate):

    #check for an existing invoice
    existing = db.query(Invoice).filter(Invoice.invoice_number == invoice.invoice_number).first()

    if existing:
        raise HTTPException(
            status_code = 409,
            detail = "Invoice already exists"
        )   

    #convert pydantic schema into a database object
    db_invoice = Invoice(**invoice.model_dump())

    # persist the invoice
    try:
        db.add(db_invoice)
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPExecution(
            status_code = 409,
            detail = "Invoice conflicts with an existing record"
        )

    #retrieve the saved record
    db.refresh(db_invoice)

    return db_invoice

# Retrieve all invoices
def get_invoices(db: Session):
    return db.query(Invoice).all()


# Retrieve a specific invoice by ID
def get_invoice(db: Session, invoice_id: int):

    # Query the database for the requested invoice
    invoice = db.query(Invoice).filter(
        Invoice.id == invoice_id
    ).first()

    # Return a 404 if the invoice does not exist
    if not invoice:
        raise HTTPException(
            status_code=404,
            detail="Invoice not found"
        )

    return invoice