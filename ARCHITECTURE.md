# Federated Banking System — Technical Implementation Guide

## 📐 System Architecture

### High-Level Overview
```
┌──────────────────────────────────────────────────────────────────┐
│                    CLIENT LAYER (Web Browser)                      │
│  ┌────────────────────────────────────────────────────────────┐  │
│  │ Frontend (frontend/index.html, dashboard.html, etc.)       │  │
│  │ - Bank / Global / Dashboard / Messages selection           │  │
│  │ - Consolidated and local customer browsing                  │  │
│  │ - Feature visualization & source-bank badge tagging        │  │
│  │ - Results comparison across KAN and MLP                    │  │
│  │ - Interactive Chart.js model comparison                     │  │
│  │ - Customer messaging with templates                        │  │
│  └─────────────────────────┬──────────────────────────────────┘  │
│                            │ HTTP/JSON                            │
└────────────────────────────┼──────────────────────────────────────┘
                             │
┌────────────────────────────┼──────────────────────────────────────┐
│                    API LAYER (FastAPI Backend)                      │
│  ┌────────────────────────────────────────────────────────────┐  │
│  │ backend/main.py — Async API Server (Uvicorn :8000)         │  │
│  │ Routes: /api/predict, /api/banks, /api/auth/login,        │  │
│  │   /api/messages, /api/explain/{bank}, /api/bank-metrics   │  │
│  │ Auth: JWT + bcrypt + RBAC (Admin, Bank User, Analyst)     │  │
│  │ DB: SQLite (users, prediction_log, messages)              │  │
│  │ XAI: SHAP + Permutation Importance                        │  │
│  │ Docs: /docs (Swagger) + /redoc                            │  │
│  └─────────────────────────┬──────────────────────────────────┘  │
│                            │                                       │
│  ┌─────────────┬───────────┼───────────┬──────────┬──────────┐   │
│  ▼             ▼           ▼           ▼          ▼          ▼    │
└──────────────────────────────────────────────────────────────────┘
│ Bank A   Bank B   Bank C   Bank D   Bank E │ Data Layer
│ MLP/KAN  MLP/KAN  MLP/KAN  MLP/KAN  MLP/KAN│ (models/)
│ Scaler   Scaler   Scaler   Scaler   Scaler  │
│ Data     Data     Data     Data     Data     │ (data/)
└──────────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────────┐
│              FEDERATED LAYER (Flower over LAN gRPC)               │
│  flower_server.py (:8080)  ←→  flower_client.py (per bank)      │
│  FedAvg strategy  |  Config: configs/network_config.yaml          │
└──────────────────────────────────────────────────────────────────┘
```

## 🔄 Data Flow

### Customer Eligibility Check Flow
```
1. User opens http://localhost:8000 in browser
   └─> FastAPI serves frontend/index.html + CSS/JS

2. User selects Bank A
   └─> GET /api/bank/A/customers
   └─> Backend loads data/BankA_data.csv (cached in ModelService)
   └─> Returns list of customers (Pydantic-validated response)

3. User selects Customer #42
   └─> GET /api/customer/A/42
   └─> Backend retrieves 23 features
   └─> Returns CustomerDetail schema

4. User clicks "Check Eligibility"
   └─> POST /api/predict with customer features
   └─> Backend (ModelService) executes:
       ├─> 5 Local Models (Bank A–E MLP, each with own scaler)
       ├─> Global FedAvg MLP
       └─> Global FedAvg KAN
   └─> All 7 predictions auto-logged to SQLite prediction_log table

5. Results returned as PredictionResponse
   └─> 7 PredictionResult objects with:
       risk_probability, risk_level, confidence,
       accuracy, precision, recall, f1_score, roc_auc

6. Frontend renders results
   └─> Local predictions grid + Global federated section
```

## 🏗️ Component Details

### Frontend (frontend/)
- **Technology**: Vanilla HTML/CSS/JavaScript + Chart.js
- **Pages**:
  - `index.html` — Landing page & bank selection hub
  - `dashboard.html` — MLP vs KAN comparison charts (Chart.js)
  - `messages.html` — Customer messaging system
  - `GlobalBank_Interface.html` — Cross-bank unified dashboard
  - `Bank{A-E}_Interface.html` — Individual bank dashboards
- **Served by**: FastAPI StaticFiles middleware

### Backend (backend/)
- **Framework**: FastAPI (async Python web framework)
- **Components**:
  - 17+ API endpoints across 6 router modules
  - JWT authentication with bcrypt password hashing
  - Role-based access control (Admin, Bank User, Global Analyst)
  - SQLite database (users, prediction_log, messages)
  - SHAP/Permutation-based feature explanations
  - Pydantic v2 request/response validation
  - Auto-generated Swagger docs at `/docs`

### Federated Learning (federated/)
- **Framework**: Flower (flwr) — production FL over gRPC
- **Server**: FedAvg strategy, configurable rounds and min_clients
- **Client**: NumPy client per bank, trains MLP locally
- **Network**: LAN-based (192.168.x.x:8080), no cloud costs

### Models (models/)
- **Local MLP**: PyTorch BankingMLP (23→64→32→16→1, ReLU, Dropout, Sigmoid)
- **Local KAN**: pykan KAN (width=[23,5,1], grid=5, k=3)
- **Global MLP/KAN**: FedAvg-aggregated weights
- **sklearn**: MLPClassifier (.pkl) as fallback mode

### Database (fedbank.db)
- **Engine**: SQLite via async SQLAlchemy + aiosqlite
- **Tables**:
  - `users`: id, username, hashed_password, role, bank_id, is_active
  - `prediction_log`: customer_id/name, bank_id, model_type, risk_probability, prediction, timestamp
  - `messages`: customer_name, bank_id, subject, body, risk_level, model_source, sent_at

## 🔌 API Protocol

### Complete Endpoint Map

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | `/api/auth/login` | None | Returns JWT token |
| POST | `/api/auth/register` | None | Create new user |
| GET | `/api/auth/users` | Admin | List all users |
| GET | `/api/banks` | None | Bank list with customer counts |
| GET | `/api/bank/{id}/customers` | None | First 20 customers |
| GET | `/api/customer/{bank}/{id}` | None | Full 23-feature detail |
| POST | `/api/predict` | None | 7 model predictions + auto-log |
| GET | `/api/predictions/history` | None | Prediction history (filterable) |
| GET | `/api/bank-metrics` | None | All bank metrics |
| GET | `/api/bank-metrics/{id}` | None | Single bank metrics |
| POST | `/api/messages` | None | Send customer message |
| GET | `/api/messages` | None | Message history (filterable) |
| GET | `/api/messages/templates` | None | Available message templates |
| POST | `/api/messages/auto-generate` | None | Template-based auto-message |
| POST | `/api/explain/{bank_id}` | None | SHAP feature explanations |
| GET | `/api/health` | None | System health check |

### Request/Response Format
```
Content-Type: application/json
CORS: Enabled (all origins)
Auth: Bearer token in Authorization header (optional for most endpoints)

Prediction Request (POST /api/predict):
{
  "features": { "LIMIT_BAL": 50000, "SEX": 2, ... (23 features) },
  "customer_name": "John Smith",
  "customer_id": "A-42"
}

Prediction Response:
{
  "predictions": [
    {
      "bank": "Bank A", "bank_id": "A", "is_global": false,
      "model_type": "local_mlp", "prediction": 0,
      "risk_probability": 0.2061, "risk_level": "Low Risk",
      "risk_color": "#27ae60", "eligible": "Eligible",
      "confidence": 58.78, "accuracy": 0.8108,
      "precision": 0.6579, "recall": 0.2852,
      "f1_score": 0.3979, "roc_auc": 0.7059
    }, ...
  ],
  "feature_values": { ... }
}
```

## 🔐 Privacy Architecture

### Data Isolation
```
Bank A                Bank B                Bank C
│                     │                     │
├─ data/BankA.csv     ├─ data/BankB.csv     ├─ data/BankC.csv
│  (6,000 records)    │  (6,000 records)    │  (6,000 records)
│  (private)          │  (private)          │  (private)
│                     │                     │
└─ (NEVER SHARED)     └─ (NEVER SHARED)     └─ (NEVER SHARED)
```

### Privacy Guarantees
1. **Data Privacy**: Raw customer records never leave their bank
2. **Model Privacy**: Only model weights shared during FL (not data)
3. **Auth Privacy**: Passwords hashed with bcrypt, JWT tokens expire after 8 hours
4. **Prediction Privacy**: All predictions logged for audit trail

## 🚀 Deployment

### Development
```bash
python run.py  # FastAPI + Uvicorn on port 8000
```

### Production
```bash
uvicorn backend.main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Flower FL (LAN)
```bash
python federated/flower_server.py                          # Server
python federated/flower_client.py --bank A --server IP:8080  # Client
```

## 🧪 Testing

### Running Tests
```bash
pytest tests/ -v
```

### Test Coverage
- `test_api.py` — Health, banks, customers, auth flow, messages, history
- `test_prediction.py` — Valid/missing/empty/extra/zero/negative/extreme inputs
- `test_scaling.py` — Scaler existence, features, shape, inverse, batch
- `test_fedavg.py` — Identical models, mean, architecture, output, params
- `test_validation.py` — Response schemas, value ranges, error formats

### Test API Endpoints (curl)
```bash
# Health check
curl http://localhost:8000/api/health

# Get banks
curl http://localhost:8000/api/banks

# Login
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}'

# Predict
curl -X POST http://localhost:8000/api/predict \
  -H "Content-Type: application/json" \
  -d '{"features": {"LIMIT_BAL":50000, ...}}'
```

---

This architecture provides a scalable, secure, and production-grade foundation for federated learning banking systems!
