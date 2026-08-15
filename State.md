# 📄 Model Code Implementation Details

This document states the code and functions for **MLP**, **KAN**, **FedAvg**, **XAI**, and **Auth** in the Federated Banking System v3.0.

---

## 🧠 1. MLP — `ml/mlp.py`

```python
class BankingMLP(nn.Module):
    def __init__(self, input_size=23):
        super().__init__()
        self.layers = nn.Sequential(
            nn.Linear(input_size, 64), nn.ReLU(), nn.Dropout(0.3),
            nn.Linear(64, 32), nn.ReLU(), nn.Dropout(0.3),
            nn.Linear(32, 16), nn.ReLU(),
            nn.Linear(16, 1), nn.Sigmoid()
        )
    def forward(self, x):
        return self.layers(x)
```

Architecture: `23 → 64 → 32 → 16 → 1`. Loaded by `backend/services/model_service.py`.

---

## 🌀 2. KAN — `pykan` library

```python
global_kan = KAN(width=[23, 5, 1], grid=5, k=3, seed=42)
```

- `width=[23, 5, 1]`: 23 inputs, 5 hidden, 1 output
- `grid=5`: B-spline intervals | `k=3`: Cubic splines
- Trained with LBFGS optimizer

---

## 🌐 3. FedAvg

### Legacy (`federated_train.py`)
```python
def federated_averaging(global_model, local_models):
    global_dict = global_model.state_dict()
    for key in global_dict.keys():
        global_dict[key] = torch.stack(
            [local.state_dict()[key].float() for local in local_models]
        ).mean(dim=0)
    global_model.load_state_dict(global_dict)
    return global_model
```

### v3.0 — Flower (`federated/flower_server.py`)
```python
strategy = fl.server.strategy.FedAvg(fraction_fit=1.0, min_fit_clients=2)
fl.server.start_server(server_address="0.0.0.0:8080",
    config=fl.server.ServerConfig(num_rounds=3), strategy=strategy)
```

---

## 🔎 4. XAI — `backend/services/xai_service.py`

- **SHAP** KernelExplainer for sklearn models
- **Permutation importance** for PyTorch models
- API: `POST /api/explain/{bank_id}`

---

## 🔐 5. Auth — `backend/auth/dependencies.py`

- JWT via `python-jose`, bcrypt password hashing
- `require_role(*roles)` dependency for RBAC
- Roles: admin, bank_user, global_analyst

---

| Feature | MLP | KAN |
|---------|-----|-----|
| Core Layer | `nn.Linear` | `B-spline` edges |
| Activation | `nn.ReLU` (Fixed) | Spline Coefficients (Learned) |
| Optimizer | Adam | LBFGS |
| Location | `ml/mlp.py` | `pykan` library |
| FL | Flower NumPyClient | Flower NumPyClient |
