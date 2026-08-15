"""
Pydantic schemas for request/response validation.
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


# ── Auth ──
class TokenRequest(BaseModel):
    username: str = Field(..., min_length=1, max_length=50)
    password: str = Field(..., min_length=1)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    role: str
    bank_id: Optional[str] = None


class UserCreate(BaseModel):
    username: str = Field(..., min_length=2, max_length=50)
    password: str = Field(..., min_length=4)
    role: str = Field(default="bank_user", pattern="^(admin|bank_user|global_analyst)$")
    bank_id: Optional[str] = None


class UserResponse(BaseModel):
    id: int
    username: str
    role: str
    bank_id: Optional[str]
    is_active: bool


# ── Predictions ──
class PredictionRequest(BaseModel):
    features: dict[str, float]
    customer_name: Optional[str] = None
    customer_id: Optional[str] = None


class PredictionResult(BaseModel):
    bank: str
    bank_id: str
    is_global: bool
    model_type: str
    prediction: int
    risk_probability: float
    risk_level: str
    risk_color: str
    eligible: str
    confidence: float
    accuracy: Optional[float] = None
    precision: Optional[float] = None
    recall: Optional[float] = None
    f1_score: Optional[float] = None
    roc_auc: Optional[float] = None


class PredictionResponse(BaseModel):
    predictions: list[PredictionResult]
    feature_values: dict[str, float]


# ── Banks ──
class BankInfo(BaseModel):
    id: str
    name: str
    customers: int


class BankListResponse(BaseModel):
    banks: list[BankInfo]


# ── Customer ──
class CustomerSummary(BaseModel):
    id: int
    limit_bal: float
    age: float
    default_status: int


class CustomerDetail(BaseModel):
    customer_id: int
    bank: str
    features: dict[str, float]
    actual_default: int


# ── Messages ──
class MessageCreate(BaseModel):
    customer_name: str
    bank_id: str
    subject: str
    body: str
    risk_level: Optional[str] = None
    model_source: Optional[str] = None


class MessageResponse(BaseModel):
    id: int
    customer_name: str
    bank_id: str
    subject: str
    body: str
    risk_level: Optional[str]
    model_source: Optional[str]
    sent_at: datetime


# ── Prediction History ──
class PredictionLogResponse(BaseModel):
    id: int
    customer_id: Optional[str]
    customer_name: Optional[str]
    bank_id: str
    model_type: str
    risk_probability: float
    prediction: int
    risk_level: str
    confidence: Optional[float]
    timestamp: datetime


# ── XAI ──
class FeatureContribution(BaseModel):
    feature: str
    importance: float
    direction: str  # increases_risk, decreases_risk, neutral


class XAIResponse(BaseModel):
    customer_name: Optional[str]
    risk_probability: float
    risk_level: str
    feature_contributions: list[FeatureContribution]


# ── Metrics ──
class BankMetrics(BaseModel):
    bank: str
    train_accuracy: Optional[float] = None
    test_accuracy: Optional[float] = None
    train_auc: Optional[float] = None
    test_auc: Optional[float] = None
    precision: Optional[float] = None
    recall: Optional[float] = None
    f1_score: Optional[float] = None
