# 🏦 FEDERATED BANKING SYSTEM — BACKEND CODE & MODEL SPECIFICATIONS

## 📋 Table of Contents
1. [Backend FastAPI Application](#backend-fastapi-application)
2. [Model Training Code](#model-training-code)
3. [Trained Model Specifications](#trained-model-specifications)
4. [Feature Definitions](#feature-definitions)
5. [Model Performance Metrics](#model-performance-metrics)
6. [API Endpoints](#api-endpoints)
7. [Authentication](#authentication)
8. [Database Schema](#database-schema)
9. [Setup & Deployment](#setup--deployment)

---

## 🔧 Backend FastAPI Application

### Entry Point: `run.py`
```python
import uvicorn
if __name__ == "__main__":
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)
```

### Main Application: `backend/main.py`
- FastAPI app with lifespan events (startup: load models, seed users, create DB tables)
- 6 router modules registered under `/api` prefix
- CORS middleware (all origins)
- Static file serving for `frontend/` directory
- Auto-generated Swagger docs at `/docs`

### Model Service: `backend/services/model_service.py`
- Singleton pattern — loads and caches all models, scalers, data
- Supports two modes: `sklearn` (.pkl) and `pytorch_fl_kan` (.pt)
- `predict_all_banks(features)` → returns 7 predictions (5 local + 2 global)

### XAI Service: `backend/services/xai_service.py`
- SHAP KernelExplainer for sklearn models
- Permutation importance fallback for PyTorch models
- Returns top 10 feature contributions with direction

---

## 🧠 Model Training Code

### Legacy: `train_bank_models.py` (scikit-learn)
Trains 5 MLPClassifier models (64→32→16, max_iter=500, early stopping).

### Legacy: `federated_train.py` (PyTorch FedAvg)
Runs 3 federated rounds with 5 banks, trains MLP + KAN locally.

### v3.0: `federated/flower_client.py` (Flower)
NumPy client per bank — integrates with Flower server for production FL.

---

## 🎯 Trained Model Specifications

### MLP Architecture (PyTorch)
```
Input(23) → Linear(64) → ReLU → Dropout(0.3)
         → Linear(32) → ReLU → Dropout(0.3)
         → Linear(16) → ReLU
         → Linear(1) → Sigmoid → Output
```

### KAN Architecture (pykan)
```
Input(23) → KAN Layer [23→5] with B-spline(grid=5, k=3)
         → KAN Layer [5→1] with B-spline(grid=5, k=3)
         → Output
```

### Training Configuration
| Parameter | MLP | KAN |
|-----------|-----|-----|
| Optimizer | Adam (lr=0.001) | LBFGS |
| Loss | BCE | MSE |
| FL Rounds | 3 | 3 |
| Local Epochs | 2 | 2 |
| Early Stopping | Yes (patience=20) | No |

---

## 📊 Feature Definitions

### 23 Input Features

| # | Feature | Category | Description |
|---|---------|----------|-------------|
| 1 | LIMIT_BAL | Demographic | Credit Limit (NT$) |
| 2 | SEX | Demographic | 1=male, 2=female |
| 3 | EDUCATION | Demographic | 1=grad, 2=uni, 3=HS, 4=other |
| 4 | MARRIAGE | Demographic | 1=married, 2=single, 3=divorced |
| 5 | AGE | Demographic | Years |
| 6–11 | PAY_1–PAY_6 | Payment | Repayment status (months past due) |
| 12–17 | BILL_AMT1–6 | Billing | Bill statement amounts (NT$) |
| 18–23 | PAY_AMT1–6 | Payment | Previous payment amounts (NT$) |

**Target:** `default` — Binary (0=No, 1=Yes)

---

## 📈 Model Performance Metrics

| Bank | Train Acc | Test Acc | Train AUC | Test AUC | Precision | Recall | F1 |
|------|-----------|----------|-----------|----------|-----------|--------|-----|
| A | 81.96% | 81.08% | 0.7905 | 0.7059 | 65.79% | 28.52% | 0.398 |
| B | 82.40% | 80.17% | 0.8106 | 0.7294 | 62.18% | 35.14% | 0.449 |
| C | 82.77% | 79.92% | 0.8096 | 0.7567 | 64.53% | 38.14% | 0.479 |
| D | 85.67% | 82.50% | 0.8427 | 0.7582 | 60.90% | 38.93% | 0.475 |
| E | 83.00% | 81.83% | 0.7517 | 0.7255 | 60.74% | 39.13% | 0.476 |
| **Avg** | **83.16%** | **81.10%** | **0.8010** | **0.7351** | **62.83%** | **35.97%** | **0.455** |

---

## 🔌 API Endpoints

### Authentication
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/login` | Returns JWT token |
| POST | `/api/auth/register` | Create user |
| GET | `/api/auth/users` | List users (admin only) |

### Banks & Customers
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/banks` | Bank list with counts |
| GET | `/api/bank/{id}/customers` | Customer list |
| GET | `/api/customer/{bank}/{id}` | Customer details (23 features) |

### Predictions
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/predict` | 7-model prediction + auto-log |
| GET | `/api/predictions/history` | Prediction history |

### Metrics & XAI
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/bank-metrics` | All bank metrics |
| POST | `/api/explain/{bank_id}` | SHAP explanations |

### Messages
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/messages` | Send message |
| GET | `/api/messages` | Message history |
| GET | `/api/messages/templates` | Available templates |

### System
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/health` | Health check |

---

## 🔐 Authentication

### JWT Token Flow
```
POST /api/auth/login { "username": "admin", "password": "admin123" }
→ { "access_token": "eyJ...", "token_type": "bearer", "role": "admin" }

# Use token in subsequent requests:
Authorization: Bearer eyJ...
```

### Default Users (seeded on startup)
| Username | Password | Role |
|----------|----------|------|
| admin | admin123 | admin |
| analyst | analyst123 | global_analyst |
| banka–banke | bank{x}123 | bank_user |

---

## 🗄️ Database Schema

**Engine:** SQLite (`fedbank.db`) via async SQLAlchemy

### Users Table
| Column | Type | Description |
|--------|------|-------------|
| id | Integer (PK) | Auto-increment |
| username | String (unique) | Login name |
| hashed_password | String | bcrypt hash |
| role | String | admin / bank_user / global_analyst |
| bank_id | String (nullable) | Associated bank (A–E) |
| is_active | Boolean | Account status |

### Prediction Log Table
| Column | Type | Description |
|--------|------|-------------|
| id | Integer (PK) | Auto-increment |
| customer_id | String | Customer identifier |
| customer_name | String | Customer name |
| bank_id | String | Bank that made prediction |
| model_type | String | local_mlp / fedavg_kan / etc. |
| risk_probability | Float | 0.0–1.0 |
| prediction | Integer | 0 or 1 |
| timestamp | DateTime | Auto-set |

### Messages Table
| Column | Type | Description |
|--------|------|-------------|
| id | Integer (PK) | Auto-increment |
| customer_name | String | Recipient |
| bank_id | String | Source bank |
| subject | String | Message subject |
| body | Text | Message content |
| risk_level | String | Low/Medium/High Risk |
| model_source | String | Which model generated this |
| sent_at | DateTime | Auto-set |

---

## ⚙️ Setup & Deployment

### Requirements
```
fastapi, uvicorn[standard], pydantic, python-jose[cryptography],
bcrypt, sqlalchemy[asyncio], aiosqlite, flwr, shap,
torch, pykan, scikit-learn, pandas, numpy, httpx,
pytest, pytest-asyncio
```

### Installation & Running
```bash
pip install -r requirements.txt
python run.py                    # FastAPI on port 8000
pytest tests/ -v                 # Run test suite
```

### Flower FL (LAN)
```bash
python federated/flower_server.py                          # Server
python federated/flower_client.py --bank A --server IP:8080  # Client
```
