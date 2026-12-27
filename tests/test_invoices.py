import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database import Base, get_db


# Configure an isolated test database
engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(bind=engine)


# Override the application's database connection
def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


# Initialize and clean up the database for each test
@pytest.fixture
def client():
    Base.metadata.create_all(bind=engine)
    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.clear()
        Base.metadata.drop_all(bind=engine)


# Define reusable sample invoice data
@pytest.fixture
def sample_invoice():
    return {
        "invoice_number": "INV-1001",
        "vendor": "ABC Energy Services",
        "amount": 12500.00,
        "currency": "USD",
        "invoice_date": "2026-12-26"
    }


# Test application health
def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


# Test successful invoice creation
def test_create_invoice(client, sample_invoice):
    response = client.post("/invoices", json=sample_invoice)
    assert response.status_code == 201
    assert response.json()["invoice_number"] == "INV-1001"


# Test duplicate invoice rejection
def test_duplicate_invoice(client, sample_invoice):
    client.post("/invoices", json=sample_invoice)
    response = client.post("/invoices", json=sample_invoice)
    assert response.status_code == 409


# Test negative amount rejection
def test_invalid_amount(client, sample_invoice):
    sample_invoice["amount"] = -500
    response = client.post("/invoices", json=sample_invoice)
    assert response.status_code == 422


# Test retrieval of all invoices
def test_get_invoices(client, sample_invoice):
    client.post("/invoices", json=sample_invoice)
    response = client.get("/invoices")
    assert response.status_code == 200
    assert len(response.json()) == 1


# Test retrieval of an individual invoice
def test_get_invoice(client, sample_invoice):
    created = client.post("/invoices", json=sample_invoice)
    invoice_id = created.json()["id"]

    response = client.get(f"/invoices/{invoice_id}")
    assert response.status_code == 200
    assert response.json()["id"] == invoice_id


# Test nonexistent invoice handling
def test_invoice_not_found(client):
    response = client.get("/invoices/999")
    assert response.status_code == 404