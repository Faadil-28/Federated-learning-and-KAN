# 📁 Project Structure — Code & Function Documentation

## Directory Overview

```
Federated Banking System Complete/
├── backend/                       # FastAPI backend package
│   ├── __init__.py
│   ├── main.py                    # FastAPI app with lifespan events, router registration
│   ├── config.py                  # Centralized config (paths, JWT secret, FL settings)
│   ├── database.py                # SQLAlchemy models: User, PredictionLog, Message
│   ├── auth/
│   │   ├── __init__.py
│   │   ├── dependencies.py        # JWT verify, bcrypt hash, require_role() factory
│   │   └── router.py              # /api/auth/login, /register, /users
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── banks.py               # /api/banks, /api/bank/{id}/customers, /api/customer
│   │   ├── predictions.py         # /api/predict (with auto-logging), /api/predictions/history
│   │   ├── metrics.py             # /api/bank-metrics, /api/bank-metrics/{bank_id}
│   │   ├── messages.py            # /api/messages (CRUD), /api/messages/templates, /auto-generate
│   │   └── xai.py                 # /api/explain/{bank_id} — SHAP explanations
│   ├── services/
│   │   ├── __init__.py
│   │   ├── model_service.py       # Singleton: loads all models/scalers, runs predictions
│   │   └── xai_service.py         # SHAP KernelExplainer + permutation importance fallback
│   └── models/
│       ├── __init__.py
│       └── schemas.py             # All Pydantic request/response schemas
├── federated/                     # Flower federated learning
│   ├── __init__.py
│   ├── flower_server.py           # FedAvg aggregation server (gRPC :8080)
│   └── flower_client.py           # NumPy client per bank (CLI args)
├── ml/                            # Machine learning models
│   ├── __init__.py
│   └── mlp.py                     # BankingMLP(nn.Module) class definition
├── frontend/                      # Static frontend (served by FastAPI)
│   ├── index.html                 # Landing page hub
│   ├── dashboard.html             # MLP vs KAN comparison dashboard (Chart.js)
│   ├── messages.html              # Customer messaging page
│   ├── GlobalBank_Interface.html  # Unified global bank dashboard
│   ├── Bank{A-E}_Interface.html   # Individual bank dashboards
│   ├── css/
│   │   ├── styles.css             # Landing page design system
│   │   └── bank-dashboard.css     # Bank dashboard shared styles
│   └── js/
│       └── bank-shared.js         # Shared JS: login, search, predictions, API calls
├── data/                          # Customer datasets
│   ├── Bank{A-E}_data.csv         # 6,000 rows × 24 columns each
│   └── feature_names.json         # Array of 23 feature names
├── models/                        # Trained model weights & metrics
│   ├── Bank{A-E}_model.pkl        # scikit-learn MLP models
│   ├── Bank{A-E}_scaler.pkl       # StandardScaler objects
│   ├── Bank{A-E}_mlp_local.pt     # PyTorch local MLP weights
│   ├── Bank{A-E}_kan_local.pt     # PyTorch local KAN weights
│   ├── Bank{A-E}_metrics.json     # Per-bank performance metrics
│   ├── global_fedavg_mlp.pt       # Global federated MLP weights
│   ├── global_fedavg_kan.pt       # Global federated KAN weights
│   └── all_bank_metrics.json      # Aggregated metrics
├── tests/                         # Automated test suite
│   ├── conftest.py                # Shared fixtures, async client, sample features
│   ├── test_api.py                # Endpoint validation, auth flows
│   ├── test_prediction.py         # Valid/missing/empty/extra/extreme inputs
│   ├── test_scaling.py            # Scaler correctness, roundtrip tests
│   ├── test_fedavg.py             # Weight aggregation math
│   └── test_validation.py         # Response schema validation
├── configs/                       # Configuration files
│   ├── model_config.json          # Model mode flag (sklearn or pytorch_fl_kan)
│   └── network_config.yaml        # Flower FL: server address, rounds, min_clients
├── run.py                         # Entry point: python run.py
├── requirements.txt               # All Python dependencies
├── fedbank.db                     # SQLite database (auto-created)
├── app.py                         # [LEGACY] Original Flask backend
├── federated_train.py             # [LEGACY] Original manual FedAvg script
├── train_bank_models.py           # [LEGACY] sklearn training script
└── [documentation .md files]
```

---

## 🖥️ Frontend Files

### `frontend/index.html` — Main Landing Page
**Purpose:** Central hub displaying all 5 banks + Global Bank, MLP vs KAN comparison, federated learning explanation, and getting started guide.

**Navigation Links:** Banks, MLP vs KAN, Architecture, **Dashboard**, **Messages**, Get Started

### `frontend/dashboard.html` — Model Comparison Dashboard *(NEW in v3.0)*
**Purpose:** Interactive Chart.js dashboard comparing MLP and KAN performance across all banks.

**Charts:** Accuracy bars, Precision/Recall grouped bars, AUC line chart, Radar (overall), Metrics table.

**Features:** Bank filter dropdown, Model type filter, auto-loads metrics from API.

### `frontend/messages.html` — Customer Messaging *(NEW in v3.0)*
**Purpose:** Compose and manage secure customer communications with template support.

**Features:**
- Quick templates: ⚠️ High Risk Alert, 🎉 Credit Increase, 📋 Payment Reminder
- Compose form with customer name, bank, subject, body, risk level, model source
- Message history with bank filtering
- Toast notifications for send confirmation

### `frontend/js/bank-shared.js` — Shared Bank Logic
**Functions:**

| Function | Description |
|----------|-------------|
| `handleLogin(event)` | Validates form, hides login, shows dashboard |
| `logout()` | Resets UI state, shows login page |
| `searchCustomer()` | Searches `bankCustomers` array by name (case-insensitive) |
| `displayCustomerInfo(customer, container)` | Renders customer profile card |
| `checkCrossEligibility()` | Sends 23 features to `/api/predict` on port 8000 |
| `displayEligibilityResults(predictions)` | Renders local + global prediction results |

**API URL:** `http://localhost:8000/api` (FastAPI)

---

## 🔧 Backend Files

### `backend/main.py` — FastAPI Application
**Purpose:** Main application with lifespan events, router registration, CORS, and static file serving.

**Lifespan Events:**
- Startup: Initialize SQLite tables, load all models, seed default users (admin, analyst, bank users)
- Shutdown: Cleanup

**Routers Registered:**
| Router | Prefix | Tag |
|--------|--------|-----|
| `auth_router` | `/api/auth` | Authentication |
| `banks_router` | `/api` | Banks & Customers |
| `predictions_router` | `/api` | Predictions |
| `metrics_router` | `/api` | Metrics |
| `messages_router` | `/api` | Messages |
| `xai_router` | `/api` | Explainable AI |

### `backend/services/model_service.py` — Model Service (Singleton)
**Purpose:** Loads and caches all models, scalers, and data. Provides `predict_all_banks()` method.

**Supports:** sklearn `.pkl` models and PyTorch `.pt` models (MLP + KAN)

### `backend/services/xai_service.py` — XAI Service
**Purpose:** Computes per-prediction feature contributions.

**Methods:**
| Method | Description |
|--------|-------------|
| `compute_feature_importance(features, bank_id)` | Main entry — SHAP for sklearn, permutation for PyTorch |
| `_permutation_importance(...)` | Measures prediction change when each feature is zeroed |
| `_get_prediction(scaled, bank_id)` | Gets risk probability from any model type |

### `backend/auth/dependencies.py` — Auth Helpers
**Functions:**
| Function | Description |
|----------|-------------|
| `verify_password(plain, hashed)` | bcrypt verification |
| `get_password_hash(password)` | bcrypt hashing |
| `create_access_token(data)` | JWT token generation |
| `get_current_user(token, db)` | Extracts user from JWT (optional — allows demo mode) |
| `require_auth(user)` | Strict 401 if no valid token |
| `require_role(*roles)` | Dependency factory for RBAC (e.g., admin-only) |

### `backend/models/schemas.py` — Pydantic Schemas
All request/response models: `TokenRequest`, `TokenResponse`, `UserCreate`, `PredictionRequest`, `PredictionResponse`, `MessageCreate`, `MessageResponse`, `XAIResponse`, `BankMetrics`, etc.

---

## 🌸 Federated Learning Files

### `federated/flower_server.py`
**Purpose:** Flower aggregation server using FedAvg strategy over gRPC.

**Config:** Reads from `configs/network_config.yaml` (rounds, min_clients, fraction_fit).

### `federated/flower_client.py`
**Purpose:** Per-bank Flower NumPy client. Each bank PC runs this.

**CLI Args:** `--bank A`, `--server 192.168.x.x:8080`, `--epochs 2`

**Class:** `BankClient(fl.client.NumPyClient)` with `get_parameters`, `set_parameters`, `fit`, `evaluate`.

---

## 🧪 Test Files

| File | Tests | Description |
|------|-------|-------------|
| `conftest.py` | Fixtures | Async client, DB setup, sample features |
| `test_api.py` | 8 tests | Health, banks, customers, auth, messages, history |
| `test_prediction.py` | 7 tests | Valid, missing, empty, extra, zero, negative, extreme |
| `test_scaling.py` | 6 tests | Scaler existence, features, shape, inverse, batch |
| `test_fedavg.py` | 5 tests | Identical models, two-model mean, architecture, output, params |
| `test_validation.py` | 7 tests | Response schemas, value ranges, error formats |

---

## 🚀 Deployment Architecture

### Development (Current)
```bash
python run.py  # FastAPI + Uvicorn on port 8000 (serves frontend + API)
```

### Production
```bash
uvicorn backend.main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Flower FL (LAN)
```bash
# Server:
python federated/flower_server.py

# Clients:
python federated/flower_client.py --bank A --server 192.168.x.x:8080
```

**Note:** Update `API_URL` in `frontend/js/bank-shared.js` when deploying to a remote server.
