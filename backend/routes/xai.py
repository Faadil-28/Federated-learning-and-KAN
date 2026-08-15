"""
XAI (Explainable AI) routes.
"""
from fastapi import APIRouter, HTTPException
from backend.models.schemas import XAIResponse, FeatureContribution
from backend.services.xai_service import compute_feature_importance
from backend.services.model_service import model_service

router = APIRouter(prefix="/api", tags=["Explainable AI"])


@router.post("/explain/{bank_id}", response_model=XAIResponse)
async def explain_prediction(
    bank_id: str,
    features: dict,
    customer_name: str = None,
):
    """
    Get feature contributions for a prediction from a specific bank's model.
    Returns SHAP or permutation-based importance values.
    """
    if bank_id not in model_service.bank_scalers and bank_id != "GLOBAL":
        raise HTTPException(status_code=400, detail=f"Invalid bank_id: {bank_id}")

    # Compute importance
    contributions = compute_feature_importance(features, bank_id=bank_id)

    # Also get the base prediction
    import numpy as np
    import torch

    feature_values = np.array(
        [features.get(f, 0.0) for f in model_service.feature_names]
    ).reshape(1, -1)
    scaled = model_service.bank_scalers[bank_id].transform(feature_values)

    if model_service.model_mode == "pytorch_fl_kan":
        with torch.no_grad():
            risk_prob = float(
                model_service.bank_models_mlp[bank_id](torch.FloatTensor(scaled)).item()
            )
    else:
        risk_prob = float(
            model_service.bank_models_mlp[bank_id].predict_proba(scaled)[0, 1]
        )

    risk_level = model_service._risk_level(risk_prob)

    return XAIResponse(
        customer_name=customer_name,
        risk_probability=round(risk_prob, 4),
        risk_level=risk_level,
        feature_contributions=[FeatureContribution(**c) for c in contributions[:10]],
    )
