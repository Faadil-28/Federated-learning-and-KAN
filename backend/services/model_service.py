"""
Model loading, caching, and inference service.
Handles both sklearn (.pkl) and PyTorch (.pt) MLP/KAN models.
"""
import json
import pickle
from pathlib import Path
from typing import Optional

import numpy as np
import torch

from backend.config import BANKS, DATA_DIR, MODELS_DIR, CONFIGS_DIR
from ml.mlp import BankingMLP

try:
    from kan import KAN
except ImportError:
    KAN = None

import pandas as pd


class ModelService:
    """Singleton service for model loading and prediction."""

    def __init__(self):
        self.bank_data: dict[str, pd.DataFrame] = {}
        self.bank_scalers: dict = {}
        self.bank_models_mlp: dict = {}
        self.bank_models_kan: dict = {}
        self.global_models: dict = {}
        self.feature_names: list[str] = []
        self.model_mode: str = "sklearn"
        self.bank_metrics: dict[str, dict] = {}
        self.computed_metrics: list[dict] = []
        self._loaded = False

    def initialize(self):
        """Load all bank data, models, scalers, and metrics."""
        if self._loaded:
            return

        # Feature names
        with open(DATA_DIR / "feature_names.json", "r") as f:
            self.feature_names = json.load(f)

        # Check model mode
        config_path = CONFIGS_DIR / "model_config.json"
        if config_path.exists():
            with open(config_path, "r") as f:
                config = json.load(f)
                if config.get("mode") == "pytorch_fl_kan":
                    self.model_mode = "pytorch_fl_kan"

        # Load per-bank resources
        for bank in BANKS:
            bank_name = f"Bank{bank}"

            # Data
            self.bank_data[bank] = pd.read_csv(DATA_DIR / f"{bank_name}_data.csv")

            # Scaler
            with open(MODELS_DIR / f"{bank_name}_scaler.pkl", "rb") as f:
                self.bank_scalers[bank] = pickle.load(f)

            # Metrics
            metrics_path = MODELS_DIR / f"{bank_name}_metrics.json"
            if metrics_path.exists():
                with open(metrics_path, "r") as f:
                    self.bank_metrics[bank] = json.load(f)

            # Models
            if self.model_mode == "pytorch_fl_kan":
                mlp = BankingMLP(len(self.feature_names))
                mlp.load_state_dict(torch.load(MODELS_DIR / f"{bank_name}_mlp_local.pt", weights_only=True))
                mlp.eval()
                self.bank_models_mlp[bank] = mlp

                if KAN:
                    try:
                        kan_model = KAN(width=[len(self.feature_names), 5, 1], grid=5, k=3)
                        kan_model.load_state_dict(torch.load(MODELS_DIR / f"{bank_name}_kan_local.pt", weights_only=True))
                        kan_model.eval()
                        self.bank_models_kan[bank] = kan_model
                    except Exception as e:
                        print(f"[WARN] Could not load KAN for {bank_name}: {e}")
            else:
                with open(MODELS_DIR / f"{bank_name}_model.pkl", "rb") as f:
                    self.bank_models_mlp[bank] = pickle.load(f)

        # Global federated models
        if self.model_mode == "pytorch_fl_kan":
            g_mlp = BankingMLP(len(self.feature_names))
            g_mlp.load_state_dict(torch.load(MODELS_DIR / "global_fedavg_mlp.pt", weights_only=True))
            g_mlp.eval()
            self.global_models["MLP"] = g_mlp

            if KAN:
                try:
                    g_kan = KAN(width=[len(self.feature_names), 5, 1], grid=5, k=3)
                    g_kan.load_state_dict(torch.load(MODELS_DIR / "global_fedavg_kan.pt", weights_only=True))
                    g_kan.eval()
                    self.global_models["KAN"] = g_kan
                except Exception as e:
                    print(f"[WARN] Could not load global KAN: {e}")

        self._loaded = True
        print(f"[OK] All models loaded (mode: {self.model_mode})")

        # Compute genuine MLP vs KAN metrics from test data
        self._compute_all_metrics()

    # ── Metrics computation ──

    def _compute_all_metrics(self):
        """Evaluate MLP and KAN models on held-out test data to get genuine, separate metrics."""
        from sklearn.model_selection import train_test_split
        from sklearn.metrics import accuracy_score, roc_auc_score, precision_score, recall_score, f1_score

        self.computed_metrics = []

        for bank in BANKS:
            df = self.bank_data[bank]
            X = df[self.feature_names].values
            y = df["default"].values

            _, X_test, _, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
            X_test_scaled = self.bank_scalers[bank].transform(X_test)

            if self.model_mode == "pytorch_fl_kan":
                X_tensor = torch.FloatTensor(X_test_scaled)

                # MLP metrics
                with torch.no_grad():
                    mlp_out = self.bank_models_mlp[bank](X_tensor).numpy().flatten()
                mlp_probs = np.clip(mlp_out, 0.0, 1.0)
                mlp_preds = (mlp_probs > 0.5).astype(int)
                self.computed_metrics.append(
                    self._calc_metrics(y_test, mlp_preds, mlp_probs, bank, "MLP")
                )

                # KAN metrics
                if bank in self.bank_models_kan:
                    with torch.no_grad():
                        kan_out = self.bank_models_kan[bank](X_tensor).numpy().flatten()
                    kan_probs = np.clip(kan_out, 0.0, 1.0)
                    kan_preds = (kan_probs > 0.5).astype(int)
                    self.computed_metrics.append(
                        self._calc_metrics(y_test, kan_preds, kan_probs, bank, "KAN")
                    )
            else:
                # sklearn mode — only MLP available
                model = self.bank_models_mlp[bank]
                mlp_probs = model.predict_proba(X_test_scaled)[:, 1]
                mlp_preds = model.predict(X_test_scaled)
                self.computed_metrics.append(
                    self._calc_metrics(y_test, mlp_preds, mlp_probs, bank, "MLP")
                )

        print(f"[OK] Computed metrics: {len(self.computed_metrics)} model-bank entries")

    @staticmethod
    def _calc_metrics(y_true, y_pred, y_prob, bank, model_type):
        from sklearn.metrics import accuracy_score, roc_auc_score, precision_score, recall_score, f1_score

        try:
            auc = float(roc_auc_score(y_true, y_prob))
        except ValueError:
            auc = 0.0

        return {
            "bank": f"Bank {bank}",
            "bank_id": bank,
            "model_type": model_type,
            "test_accuracy": round(float(accuracy_score(y_true, y_pred)), 4),
            "test_auc": round(auc, 4),
            "precision": round(float(precision_score(y_true, y_pred, zero_division=0)), 4),
            "recall": round(float(recall_score(y_true, y_pred, zero_division=0)), 4),
            "f1_score": round(float(f1_score(y_true, y_pred, zero_division=0)), 4),
        }

    # ── Risk helpers ──

    def _risk_level(self, prob: float) -> str:
        if prob < 0.33:
            return "Low Risk"
        if prob < 0.66:
            return "Medium Risk"
        return "High Risk"

    def _risk_color(self, prob: float) -> str:
        if prob < 0.33:
            return "#27ae60"
        if prob < 0.66:
            return "#f39c12"
        return "#e74c3c"

    # ── Prediction ──

    def predict_all_banks(self, features: dict) -> dict:
        """Run prediction across all local + global models."""
        feature_values_np = np.array(
            [features.get(fname, 0.0) for fname in self.feature_names]
        ).reshape(1, -1)

        predictions = []

        # Local predictions (MLP)
        for bank in BANKS:
            scaled = self.bank_scalers[bank].transform(feature_values_np)
            metrics = self.bank_metrics.get(bank, {})

            if self.model_mode == "pytorch_fl_kan":
                scaled_t = torch.FloatTensor(scaled)
                with torch.no_grad():
                    raw = float(self.bank_models_mlp[bank](scaled_t).item())
                risk_prob = max(0.0, min(1.0, raw))
                pred_val = 1 if risk_prob > 0.5 else 0
                conf = round(abs(risk_prob - 0.5) * 200, 2)
            else:
                model = self.bank_models_mlp[bank]
                risk_prob = float(model.predict_proba(scaled)[0, 1])
                pred_val = int(model.predict(scaled)[0])
                conf = round(max(model.predict_proba(scaled)[0]) * 100, 2)

            predictions.append({
                "bank": f"Bank {bank}",
                "bank_id": bank,
                "is_global": False,
                "model_type": "local_mlp",
                "prediction": pred_val,
                "risk_probability": round(risk_prob, 4),
                "risk_level": self._risk_level(risk_prob),
                "risk_color": self._risk_color(risk_prob),
                "eligible": "Eligible" if pred_val == 0 else "Not Eligible",
                "confidence": conf,
                "accuracy": metrics.get("test_accuracy"),
                "precision": metrics.get("precision"),
                "recall": metrics.get("recall"),
                "f1_score": metrics.get("f1_score"),
                "roc_auc": metrics.get("test_auc"),
            })

        # Global predictions
        if self.model_mode == "pytorch_fl_kan":
            scaled_global = torch.FloatTensor(
                self.bank_scalers["A"].transform(feature_values_np)
            )

            # Global MLP
            with torch.no_grad():
                raw_mlp = float(self.global_models["MLP"](scaled_global).item())
            prob_g_mlp = max(0.0, min(1.0, raw_mlp))
            predictions.append({
                "bank": "GLOBAL (FedAvg MLP)",
                "bank_id": "GLOBAL",
                "is_global": True,
                "model_type": "global_mlp",
                "prediction": 1 if prob_g_mlp > 0.5 else 0,
                "risk_probability": round(prob_g_mlp, 4),
                "risk_level": self._risk_level(prob_g_mlp),
                "risk_color": self._risk_color(prob_g_mlp),
                "eligible": "Eligible" if prob_g_mlp <= 0.5 else "Not Eligible",
                "confidence": round(abs(prob_g_mlp - 0.5) * 200, 2),
            })

            # Global KAN
            if KAN and "KAN" in self.global_models:
                with torch.no_grad():
                    raw_kan = float(self.global_models["KAN"](scaled_global).item())
                prob_g_kan = max(0.0, min(1.0, raw_kan))
                predictions.append({
                    "bank": "GLOBAL (FedAvg KAN)",
                    "bank_id": "GLOBAL",
                    "is_global": True,
                    "model_type": "global_kan",
                    "prediction": 1 if prob_g_kan > 0.5 else 0,
                    "risk_probability": round(prob_g_kan, 4),
                    "risk_level": self._risk_level(prob_g_kan),
                    "risk_color": self._risk_color(prob_g_kan),
                    "eligible": "Eligible" if prob_g_kan <= 0.5 else "Not Eligible",
                    "confidence": round(abs(prob_g_kan - 0.5) * 200, 2),
                })

        return {
            "predictions": predictions,
            "feature_values": {
                self.feature_names[i]: float(feature_values_np[0, i])
                for i in range(len(self.feature_names))
            },
        }


# Singleton instance
model_service = ModelService()
