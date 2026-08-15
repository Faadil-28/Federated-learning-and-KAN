"""
FastAPI main application — Federated Banking System.
Replaces the Flask app.py with async endpoints, Swagger docs, and Pydantic validation.
"""
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from backend.config import CORS_ORIGINS, FRONTEND_DIR
from backend.database import init_db
from backend.services.model_service import model_service

# Import routers
from backend.auth.router import router as auth_router
from backend.routes.banks import router as banks_router
from backend.routes.predictions import router as predictions_router
from backend.routes.metrics import router as metrics_router
from backend.routes.messages import router as messages_router
from backend.routes.xai import router as xai_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup: init DB and load models. Shutdown: cleanup."""
    await init_db()
    model_service.initialize()

    # Seed default admin user if no users exist
    from backend.database import async_session, User
    from backend.auth.dependencies import get_password_hash
    from sqlalchemy import select

    async with async_session() as session:
        result = await session.execute(select(User).limit(1))
        if result.scalar_one_or_none() is None:
            admin = User(
                username="admin",
                hashed_password=get_password_hash("admin123"),
                role="admin",
            )
            analyst = User(
                username="analyst",
                hashed_password=get_password_hash("analyst123"),
                role="global_analyst",
            )
            # One bank user per bank
            bank_users = [
                User(username=f"bank{b.lower()}", hashed_password=get_password_hash(f"bank{b.lower()}123"),
                     role="bank_user", bank_id=b)
                for b in ["A", "B", "C", "D", "E"]
            ]
            session.add(admin)
            session.add(analyst)
            session.add_all(bank_users)
            await session.commit()
            print("[OK] Seeded default users: admin, analyst, bankA-bankE")

    print("[OK] FastAPI server ready")
    yield
    print("[OK] Shutting down")


app = FastAPI(
    title="FedBankAI — Federated Banking System",
    description="Privacy-preserving credit risk assessment using federated MLP & KAN models across 5 banks.",
    version="2.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(auth_router)
app.include_router(banks_router)
app.include_router(predictions_router)
app.include_router(metrics_router)
app.include_router(messages_router)
app.include_router(xai_router)


# Health check
@app.get("/api/health", tags=["System"])
async def health_check():
    return {
        "status": "healthy",
        "banks": ["A", "B", "C", "D", "E"],
        "model_mode": model_service.model_mode,
        "version": "2.0.0",
    }


# Serve frontend static files
app.mount("/", StaticFiles(directory=str(FRONTEND_DIR), html=True), name="frontend")
