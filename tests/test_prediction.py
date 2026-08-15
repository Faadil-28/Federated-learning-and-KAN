"""
Prediction tests — valid, missing, and invalid inputs.
"""
import pytest
from tests.conftest import SAMPLE_FEATURES


@pytest.mark.asyncio
async def test_predict_valid_input(client):
    """Valid 23-feature prediction returns results from all banks."""
    resp = await client.post("/api/predict", json={
        "features": SAMPLE_FEATURES,
        "customer_name": "Test User",
    })
    assert resp.status_code == 200
    data = resp.json()
    assert "predictions" in data
    assert len(data["predictions"]) >= 5  # At least 5 local banks
    for pred in data["predictions"]:
        assert "risk_probability" in pred
        assert 0 <= pred["risk_probability"] <= 1
        assert pred["risk_level"] in ["Low Risk", "Medium Risk", "High Risk"]
        assert pred["eligible"] in ["Eligible", "Not Eligible"]


@pytest.mark.asyncio
async def test_predict_missing_features(client):
    """Prediction with fewer than 23 features returns 400."""
    incomplete = {k: v for i, (k, v) in enumerate(SAMPLE_FEATURES.items()) if i < 10}
    resp = await client.post("/api/predict", json={"features": incomplete})
    assert resp.status_code == 400


@pytest.mark.asyncio
async def test_predict_empty_features(client):
    """Empty features dict returns 400."""
    resp = await client.post("/api/predict", json={"features": {}})
    assert resp.status_code == 400


@pytest.mark.asyncio
async def test_predict_extra_features(client):
    """Extra features beyond 23 returns 400."""
    extra = {**SAMPLE_FEATURES, "EXTRA_FEAT": 999}
    resp = await client.post("/api/predict", json={"features": extra})
    assert resp.status_code == 400


@pytest.mark.asyncio
async def test_predict_zero_values(client):
    """All-zero feature values should still return valid predictions."""
    zeros = {k: 0.0 for k in SAMPLE_FEATURES}
    resp = await client.post("/api/predict", json={"features": zeros})
    assert resp.status_code == 200
    data = resp.json()
    for pred in data["predictions"]:
        assert 0 <= pred["risk_probability"] <= 1


@pytest.mark.asyncio
async def test_predict_negative_values(client):
    """Negative feature values (valid for PAY fields) should work."""
    negative = {k: -1.0 for k in SAMPLE_FEATURES}
    resp = await client.post("/api/predict", json={"features": negative})
    assert resp.status_code == 200


@pytest.mark.asyncio
async def test_predict_extreme_values(client):
    """Extreme feature values should not crash the model."""
    extreme = {k: 999999.0 for k in SAMPLE_FEATURES}
    resp = await client.post("/api/predict", json={"features": extreme})
    assert resp.status_code == 200
    data = resp.json()
    for pred in data["predictions"]:
        assert isinstance(pred["risk_probability"], float)
