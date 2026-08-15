"""
Metrics routes — bank performance stats with MLP vs KAN comparison.
"""
from fastapi import APIRouter, Query
from backend.models.schemas import BankMetrics
from backend.services.model_service import model_service
from backend.config import BANKS

router = APIRouter(prefix="/api", tags=["Metrics"])


@router.get("/bank-metrics", response_model=dict)
async def get_bank_metrics(
    model_type: str = Query(None, description="Filter by model type: MLP or KAN"),
    bank_id: str = Query(None, description="Filter by bank ID: A, B, C, D, E"),
):
    """Get performance metrics for all banks. Supports MLP vs KAN comparison."""
    metrics = model_service.computed_metrics

    if model_type:
        metrics = [m for m in metrics if m["model_type"].upper() == model_type.upper()]
    if bank_id:
        metrics = [m for m in metrics if m.get("bank_id") == bank_id.upper()]

    return {"metrics": metrics}


@router.get("/bank-metrics/{bank_id}", response_model=dict)
async def get_single_bank_metrics(bank_id: str):
    """Get MLP and KAN metrics for a single bank."""
    metrics = [m for m in model_service.computed_metrics if m.get("bank_id") == bank_id.upper()]
    if not metrics:
        return {"metrics": [{"bank": f"Bank {bank_id}", "model_type": "MLP"}]}
    return {"metrics": metrics}
