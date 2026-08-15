"""
Pytest configuration and shared fixtures.
"""
import asyncio
import pytest
import pytest_asyncio
from httpx import AsyncClient, ASGITransport

from backend.main import app
from backend.database import init_db, engine, Base
from backend.services.model_service import model_service


@pytest.fixture(scope="session")
def event_loop():
    """Create a single event loop for the test session."""
    loop = asyncio.new_event_loop()
    yield loop
    loop.close()


@pytest_asyncio.fixture(scope="session")
async def setup_db():
    """Create tables and load models (lifespan does not run in test mode)."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    model_service.initialize()
    yield
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest_asyncio.fixture
async def client(setup_db):
    """Async test client for FastAPI."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac


# Sample feature set for testing predictions
SAMPLE_FEATURES = {
    "LIMIT_BAL": 50000, "SEX": 2, "EDUCATION": 2, "MARRIAGE": 1, "AGE": 35,
    "PAY_1": 0, "PAY_2": 0, "PAY_3": -1, "PAY_4": -1, "PAY_5": 0, "PAY_6": 0,
    "BILL_AMT1": 3000, "BILL_AMT2": 2800, "BILL_AMT3": 2500, "BILL_AMT4": 2200,
    "BILL_AMT5": 1900, "BILL_AMT6": 1600,
    "PAY_AMT1": 2000, "PAY_AMT2": 1900, "PAY_AMT3": 1800, "PAY_AMT4": 1700,
    "PAY_AMT5": 1600, "PAY_AMT6": 1500,
}
