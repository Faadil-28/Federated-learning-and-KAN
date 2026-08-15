"""
API endpoint validation tests.
"""
import pytest
from tests.conftest import SAMPLE_FEATURES


@pytest.mark.asyncio
async def test_health_check(client):
    """Health endpoint returns 200 with correct structure."""
    resp = await client.get("/api/health")
    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] == "healthy"
    assert "banks" in data
    assert len(data["banks"]) == 5


@pytest.mark.asyncio
async def test_get_banks(client):
    """Banks endpoint returns all 5 banks."""
    resp = await client.get("/api/banks")
    assert resp.status_code == 200
    data = resp.json()
    assert "banks" in data
    assert len(data["banks"]) == 5
    for bank in data["banks"]:
        assert "id" in bank
        assert "name" in bank
        assert "customers" in bank


@pytest.mark.asyncio
async def test_get_bank_customers(client):
    """Customer list endpoint returns valid data."""
    resp = await client.get("/api/bank/A/customers")
    assert resp.status_code == 200
    data = resp.json()
    assert "customers" in data
    assert len(data["customers"]) <= 20


@pytest.mark.asyncio
async def test_invalid_bank_id(client):
    """Invalid bank ID returns 400."""
    resp = await client.get("/api/bank/Z/customers")
    assert resp.status_code == 400


@pytest.mark.asyncio
async def test_customer_details(client):
    """Customer detail endpoint returns 23 features."""
    resp = await client.get("/api/customer/A/0")
    assert resp.status_code == 200
    data = resp.json()
    assert "features" in data
    assert len(data["features"]) == 23


@pytest.mark.asyncio
async def test_bank_metrics(client):
    """Metrics endpoint returns data for all banks."""
    resp = await client.get("/api/bank-metrics")
    assert resp.status_code == 200
    data = resp.json()
    assert "metrics" in data


@pytest.mark.asyncio
async def test_auth_register_and_login(client):
    """Registration and login flow."""
    # Register
    resp = await client.post("/api/auth/register", json={
        "username": "testuser", "password": "test1234",
        "role": "bank_user", "bank_id": "A",
    })
    assert resp.status_code == 201

    # Login
    resp = await client.post("/api/auth/login", json={
        "username": "testuser", "password": "test1234",
    })
    assert resp.status_code == 200
    data = resp.json()
    assert "access_token" in data
    assert data["role"] == "bank_user"


@pytest.mark.asyncio
async def test_duplicate_registration(client):
    """Duplicate username returns 400."""
    await client.post("/api/auth/register", json={
        "username": "dupuser", "password": "pass123",
    })
    resp = await client.post("/api/auth/register", json={
        "username": "dupuser", "password": "pass456",
    })
    assert resp.status_code == 400


@pytest.mark.asyncio
async def test_messages_crud(client):
    """Message create and list flow."""
    # Create
    resp = await client.post("/api/messages", json={
        "customer_name": "John Smith",
        "bank_id": "A",
        "subject": "Test Message",
        "body": "This is a test.",
        "risk_level": "Low Risk",
        "model_source": "local_mlp",
    })
    assert resp.status_code == 201

    # List
    resp = await client.get("/api/messages?bank_id=A")
    assert resp.status_code == 200
    data = resp.json()
    assert len(data) >= 1


@pytest.mark.asyncio
async def test_prediction_history(client):
    """Prediction history endpoint returns list."""
    resp = await client.get("/api/predictions/history")
    assert resp.status_code == 200
    assert isinstance(resp.json(), list)
