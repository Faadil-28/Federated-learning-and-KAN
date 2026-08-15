"""
XAI service — SHAP-based feature importance and explanations.
"""
import numpy as np
from typing import Optional

try:
    import shap
    SHAP_AVAILABLE = True
except ImportError:
    SHAP_AVAILABLE = False

from backend.services.model_service import model_service
from backend.config import BANKS


def compute_feature_importance(
    features: dict,
    bank_id: str = "A",
) -> list[dict]:
    """
    Compute feature contributions for a single prediction.
    Uses SHAP KernelExplainer for model-agnostic explanations.
    Falls back to permutation-based importance if SHAP unavailable.
    """
    feature_names = model_service.feature_names
    feature_values = np.array([features.get(f, 0.0) for f in feature_names]).reshape(1, -1)

    scaler = model_service.bank_scalers.get(bank_id)
    if scaler is None:
        return _fallback_importance(features, feature_names)

    scaled = scaler.transform(feature_values)

    if model_service.model_mode == "sklearn" and SHAP_AVAILABLE:
        model = model_service.bank_models_mlp[bank_id]

        # Use a small background sample
        bg_data = model_service.bank_data[bank_id].iloc[:100, :-1].values
        bg_scaled = scaler.transform(bg_data)

        explainer = shap.KernelExplainer(model.predict_proba, bg_scaled)
        shap_values = explainer.shap_values(scaled)

        # Get SHAP values for the positive class (default)
        if isinstance(shap_values, list):
            sv = shap_values[1][0]
        else:
            sv = shap_values[0]

        contributions = []
        for i, fname in enumerate(feature_names):
            importance = float(sv[i])
            if abs(importance) < 0.001:
                direction = "neutral"
            elif importance > 0:
                direction = "increases_risk"
            else:
                direction = "decreases_risk"
            contributions.append({
                "feature": fname,
                "importance": round(abs(importance), 4),
                "direction": direction,
            })

        contributions.sort(key=lambda x: x["importance"], reverse=True)
        return contributions

    # Fallback: permutation-based importance
    return _permutation_importance(features, feature_names, bank_id, scaled)


def _permutation_importance(
    features: dict,
    feature_names: list,
    bank_id: str,
    scaled: np.ndarray,
) -> list[dict]:
    """Permutation importance: measure prediction change when each feature is shuffled."""
    import torch

    base_pred = _get_prediction(scaled, bank_id)
    contributions = []

    for i, fname in enumerate(feature_names):
        perturbed = scaled.copy()
        # Perturb feature to its mean (0 in scaled space)
        perturbed[0, i] = 0.0
        perturbed_pred = _get_prediction(perturbed, bank_id)

        diff = base_pred - perturbed_pred
        if abs(diff) < 0.001:
            direction = "neutral"
        elif diff > 0:
            direction = "increases_risk"
        else:
            direction = "decreases_risk"

        contributions.append({
            "feature": fname,
            "importance": round(abs(diff), 4),
            "direction": direction,
        })

    contributions.sort(key=lambda x: x["importance"], reverse=True)
    return contributions


def _get_prediction(scaled: np.ndarray, bank_id: str) -> float:
    """Get risk probability for scaled features from a bank model."""
    import torch

    if model_service.model_mode == "pytorch_fl_kan":
        tensor = torch.FloatTensor(scaled)
        with torch.no_grad():
            return float(model_service.bank_models_mlp[bank_id](tensor).item())
    else:
        model = model_service.bank_models_mlp[bank_id]
        return float(model.predict_proba(scaled)[0, 1])


def _fallback_importance(features: dict, feature_names: list) -> list[dict]:
    """Simple variance-based fallback when no model access is possible."""
    contributions = []
    for fname in feature_names:
        val = features.get(fname, 0.0)
        importance = min(abs(val) / 100000.0, 1.0)  # Rough normalization
        contributions.append({
            "feature": fname,
            "importance": round(importance, 4),
            "direction": "neutral",
        })
    contributions.sort(key=lambda x: x["importance"], reverse=True)
    return contributions
