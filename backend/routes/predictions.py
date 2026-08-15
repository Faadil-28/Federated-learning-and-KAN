"""
Prediction routes with history logging.
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from backend.database import get_db, PredictionLog
from backend.models.schemas import (
    PredictionRequest, PredictionResponse, PredictionResult, PredictionLogResponse
)
from backend.services.model_service import model_service
from backend.auth.dependencies import get_current_user

router = APIRouter(prefix="/api", tags=["Predictions"])


@router.post("/predict", response_model=PredictionResponse)
async def predict_all_banks(
    req: PredictionRequest,
    db: AsyncSession = Depends(get_db),
):
    """Make predictions across all banks for a given customer."""
    if len(req.features) != len(model_service.feature_names):
        raise HTTPException(
            status_code=400,
            detail=f"Expected {len(model_service.feature_names)} features, got {len(req.features)}",
        )

    result = model_service.predict_all_banks(req.features)

    # Log predictions to database
    for pred in result["predictions"]:
        log_entry = PredictionLog(
            customer_id=req.customer_id,
            customer_name=req.customer_name,
            bank_id=pred["bank_id"],
            model_type=pred["model_type"],
            risk_probability=pred["risk_probability"],
            prediction=pred["prediction"],
            risk_level=pred["risk_level"],
            confidence=pred["confidence"],
        )
        db.add(log_entry)

    await db.commit()

    predictions = [PredictionResult(**p) for p in result["predictions"]]
    return PredictionResponse(predictions=predictions, feature_values=result["feature_values"])


@router.get("/predictions/history", response_model=list[PredictionLogResponse])
async def get_prediction_history(
    limit: int = 100,
    bank_id: str = None,
    db: AsyncSession = Depends(get_db),
):
    """Get prediction history with optional bank filter."""
    query = select(PredictionLog).order_by(PredictionLog.timestamp.desc()).limit(limit)
    if bank_id:
        query = query.where(PredictionLog.bank_id == bank_id)

    result = await db.execute(query)
    logs = result.scalars().all()

    return [
        PredictionLogResponse(
            id=log.id,
            customer_id=log.customer_id,
            customer_name=log.customer_name,
            bank_id=log.bank_id,
            model_type=log.model_type,
            risk_probability=log.risk_probability,
            prediction=log.prediction,
            risk_level=log.risk_level,
            confidence=log.confidence,
            timestamp=log.timestamp,
        )
        for log in logs
    ]
