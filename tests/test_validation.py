"""
Response format and schema validation tests.
"""
import pytest
from tests.conftest import SAMPLE_FEATURES


@pytest.mark.asyncio
async def test_prediction_response_schema(client):
    """Prediction response must have all required fields."""
    resp = await client.post("/api/predict", json={"features": SAMPLE_FEATURES})
    assert resp.status_code == 200
    data = resp.json()

    assert "predictions" in data
    assert "feature_values" in data
    assert len(data["feature_values"]) == 23

    required_fields = [
        "bank", "bank_id", "is_global", "model_type",
        "prediction", "risk_probability", "risk_level",
        "risk_color", "eligible", "confidence",
    ]
    for pred in data["predictions"]:
        for field in required_fields:
            assert field in pred, f"Missing field: {field}"


@pytest.mark.asyncio
async def test_prediction_value_ranges(client):
    """Prediction values must be within valid ranges."""
    resp = await client.post("/api/predict", json={"features": SAMPLE_FEATURES})
    data = resp.json()

    for pred in data["predictions"]:
        assert pred["prediction"] in [0, 1]
        assert 0 <= pred["risk_probability"] <= 1
        assert pred["risk_level"] in ["Low Risk", "Medium Risk", "High Risk"]
        assert pred["eligible"] in ["Eligible", "Not Eligible"]
        assert 0 <= pred["confidence"] <= 100
        assert pred["risk_color"].startswith("#")


@pytest.mark.asyncio
async def test_bank_response_schema(client):
    """Bank list response schema validation."""
    resp = await client.get("/api/banks")
    data = resp.json()
    for bank in data["banks"]:
        assert isinstance(bank["id"], str)
        assert isinstance(bank["name"], str)
        assert isinstance(bank["customers"], int)
        assert bank["customers"] > 0


@pytest.mark.asyncio
async def test_customer_detail_schema(client):
    """Customer detail response schema."""
    resp = await client.get("/api/customer/A/0")
    data = resp.json()
    assert "customer_id" in data
    assert "bank" in data
    assert "features" in data
    assert "actual_default" in data
    assert data["actual_default"] in [0, 1]


@pytest.mark.asyncio
async def test_health_response_schema(client):
    """Health endpoint response schema."""
    resp = await client.get("/api/health")
    data = resp.json()
    assert data["status"] == "healthy"
    assert isinstance(data["banks"], list)
    assert "model_mode" in data
    assert "version" in data


@pytest.mark.asyncio
async def test_message_response_schema(client):
    """Message creation returns proper schema."""
    resp = await client.post("/api/messages", json={
        "customer_name": "Schema Test",
        "bank_id": "B",
        "subject": "Test",
        "body": "Test body",
    })
    assert resp.status_code == 201
    data = resp.json()
    assert "id" in data
    assert "sent_at" in data
    assert data["customer_name"] == "Schema Test"


@pytest.mark.asyncio
async def test_error_response_format(client):
    """Error responses should have detail field."""
    resp = await client.get("/api/bank/INVALID/customers")
    assert resp.status_code == 400
    data = resp.json()
    assert "detail" in data
