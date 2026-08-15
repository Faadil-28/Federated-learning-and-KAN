"""
SQLite database setup with async SQLAlchemy.
Tables: users, prediction_log, messages
"""
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Column, Integer, String, Float, DateTime, Text, Boolean
from datetime import datetime, timezone

from backend.config import DATABASE_URL

engine = create_async_engine(DATABASE_URL, echo=False)
async_session = async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)


class Base(DeclarativeBase):
    pass


# ── User Model ──
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    role = Column(String(20), nullable=False, default="bank_user")  # admin, bank_user, global_analyst
    bank_id = Column(String(5), nullable=True)  # Which bank they belong to (null for admin/analyst)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))


# ── Prediction Log ──
class PredictionLog(Base):
    __tablename__ = "prediction_log"
    id = Column(Integer, primary_key=True, autoincrement=True)
    customer_id = Column(String(50))
    customer_name = Column(String(100))
    bank_id = Column(String(5), nullable=False)
    model_type = Column(String(30), nullable=False)  # local_mlp, local_kan, global_mlp, global_kan
    risk_probability = Column(Float)
    prediction = Column(Integer)
    risk_level = Column(String(20))
    confidence = Column(Float)
    timestamp = Column(DateTime, default=lambda: datetime.now(timezone.utc))


# ── Messages ──
class Message(Base):
    __tablename__ = "messages"
    id = Column(Integer, primary_key=True, autoincrement=True)
    customer_name = Column(String(100), nullable=False)
    bank_id = Column(String(5), nullable=False)
    subject = Column(String(200), nullable=False)
    body = Column(Text, nullable=False)
    risk_level = Column(String(20))
    model_source = Column(String(30))
    sent_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))


async def init_db():
    """Create all tables."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def get_db() -> AsyncSession:
    """Dependency to get DB session."""
    async with async_session() as session:
        yield session
