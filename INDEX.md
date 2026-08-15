# 🏦 Federated Banking System — Complete Project Package

Welcome! This is a complete, production-grade federated learning banking system. Below is a guide to all files and how to get started.

## 📋 Quick Navigation

### ⚡ Get Running in 2 Minutes
→ **Read: [QUICKSTART.md](QUICKSTART.md)**

### 📖 Full Documentation
→ **Read: [README.md](README.md)**

### 🏗️ Technical Architecture
→ **Read: [ARCHITECTURE.md](ARCHITECTURE.md)**

### 📌 Project Overview
→ **Read: [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)**

### 📁 Code Documentation
→ **Read: [Structure.md](Structure.md)**

---

## 📦 What's Included

### 🚀 Backend Application (`backend/`)
```
backend/main.py           - FastAPI app (entry point, lifespan, routers)
backend/config.py         - Centralized configuration
backend/database.py       - SQLAlchemy models (Users, Predictions, Messages)
backend/auth/             - JWT auth, bcrypt, RBAC dependencies
backend/routes/           - API routes (banks, predictions, metrics, messages, XAI)
backend/services/         - Model service, XAI service (SHAP)
backend/models/           - Pydantic schemas
```
**Status**: ✅ Complete — FastAPI + JWT + SQLite

### 🌸 Federated Learning (`federated/`)
```
federated/flower_server.py  - FedAvg server (gRPC :8080)
federated/flower_client.py  - Per-bank NumPy client
```
**Status**: ✅ Complete — Flower FL over LAN

### 🖥️ Frontend (`frontend/`)
```
frontend/index.html          - Landing page hub
frontend/dashboard.html      - MLP vs KAN dashboard (Chart.js)
frontend/messages.html       - Customer messaging
frontend/GlobalBank_*.html   - Unified cross-bank view
frontend/Bank{A-E}_*.html    - Individual bank dashboards
frontend/css/ & js/          - Shared styles and logic
```
**Status**: ✅ Complete — served by FastAPI

### 🧠 Machine Learning Models (`models/`)
```
models/Bank{A-E}_model.pkl    - scikit-learn MLP models
models/Bank{A-E}_scaler.pkl   - Feature scalers
models/Bank{A-E}_mlp_local.pt - PyTorch local MLP weights
models/Bank{A-E}_kan_local.pt - PyTorch local KAN weights
models/global_fedavg_mlp.pt   - Global federated MLP
models/global_fedavg_kan.pt   - Global federated KAN
models/Bank{A-E}_metrics.json - Performance metrics
```
**Status**: ✅ Pre-trained and ready

### 📊 Customer Data (`data/`)
```
data/Bank{A-E}_data.csv       - 6,000 customers each (526 KB avg)
data/feature_names.json       - 23 feature names
```
**Status**: ✅ Ready for browsing

### 🧪 Tests (`tests/`)
```
tests/conftest.py             - Shared fixtures
tests/test_api.py             - Endpoint validation
tests/test_prediction.py      - Prediction edge cases
tests/test_scaling.py         - Scaler correctness
tests/test_fedavg.py          - FedAvg math
tests/test_validation.py      - Schema validation
```
**Status**: ✅ 5 test files, pytest-ready

### ⚙️ Configuration (`configs/`)
```
configs/model_config.json     - Model mode (sklearn/pytorch_fl_kan)
configs/network_config.yaml   - Flower FL settings
```

---

## 🎯 How to Use This Package

### Option 1: Quick Start (2 minutes)

```bash
pip install -r requirements.txt
python run.py
# Open: http://localhost:8000
```

### Option 2: Full Exploration

1. **Start with** [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) — overview of the entire system
2. **Read** [README.md](README.md) — complete documentation with tech stack
3. **Study** [ARCHITECTURE.md](ARCHITECTURE.md) — system design, data flow, API protocol
4. **Review** [Structure.md](Structure.md) — every file, function, and class documented
5. **Explore the API**: `http://localhost:8000/docs` (Swagger interactive docs)

---

## 🔗 Key URLs (when server is running)

| URL | Description |
|-----|-------------|
| `http://localhost:8000` | Landing page |
| `http://localhost:8000/docs` | **Swagger API docs** |
| `http://localhost:8000/dashboard.html` | Model comparison charts |
| `http://localhost:8000/messages.html` | Customer messaging |
| `http://localhost:8000/redoc` | ReDoc API documentation |

---

## 🔑 Key Features at a Glance

### ✨ User-Facing
- 🏦 **5 Banks + 1 Global**: Select from Bank A–E or Global Bank
- 📊 **Dashboard**: Interactive Chart.js model comparison
- 💬 **Messages**: Template-based customer communications
- 🔎 **XAI**: SHAP-based feature explanations per prediction
- 👥 **30,000 Customers**: Browse and evaluate across banks

### 🔐 Security
- **JWT Auth**: Login, register, token-based API access
- **RBAC**: Admin, Bank User, Global Analyst roles
- **Audit Trail**: All predictions auto-logged to SQLite

### 🧠 Technical
- **FastAPI**: Async endpoints, Pydantic, Swagger docs
- **Flower FL**: Production gRPC-based federated learning
- **12 Models**: 5 MLP + 5 KAN + 1 Global MLP + 1 Global KAN
- **SHAP XAI**: Per-prediction feature importance

---

## 📚 Documentation Map

| Document | Length | Content | For Whom |
|----------|--------|---------|----------|
| **[QUICKSTART.md](QUICKSTART.md)** | 3 min | Setup and basic usage | Everyone (start here!) |
| **[README.md](README.md)** | 10 min | Complete documentation | Developers, students |
| **[ARCHITECTURE.md](ARCHITECTURE.md)** | 15 min | Technical deep dive | Architects, implementers |
| **[Structure.md](Structure.md)** | 15 min | Code-level documentation | Contributors |
| **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** | 8 min | Overview and highlights | Managers, educators |
| **[Explain.md](Explain.md)** | 10 min | MLP vs KAN proof, FL mechanics | Researchers, students |
| **[Changes.md](Changes.md)** | 5 min | Changelog (v1.0 → v3.0) | Everyone |
| **[Customer.md](Customer.md)** | 5 min | All 19 customer eligibility reports | Data analysts |
| **This file** | 5 min | Navigation guide | Everyone |

---

## ❓ FAQ

### Q: Do I need to train the models?
**A**: No! Models are pre-trained. Use `train_bank_models.py` or Flower FL only to retrain.

### Q: How do I run tests?
**A**: `pytest tests/ -v`

### Q: How do I use the API?
**A**: Open `http://localhost:8000/docs` for interactive Swagger documentation.

### Q: Is this production-ready?
**A**: The code is professional-grade. For production, add HTTPS, rotate JWT secret, and configure CORS origins.

### Q: How do I run Flower FL?
**A**: `python federated/flower_server.py` on server, `python federated/flower_client.py --bank A` on clients.

---

*Last Updated: August 2026*
*Version: 3.0 — FastAPI + Flower + JWT + XAI + Messaging*
*Status: Production Ready ✅*
