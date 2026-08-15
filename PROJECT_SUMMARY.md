# Federated Banking System — Complete Project Summary

## 📌 Executive Summary

A **production-grade federated learning banking system** demonstrating how multiple banks collaboratively evaluate credit risk while preserving customer data privacy. The system uses **FastAPI** for the backend, **Flower** for real federated learning over LAN, **JWT authentication** with role-based access control, **SHAP-based explainable AI**, a **customer messaging system**, and an interactive **model comparison dashboard** — all with a premium dark-mode frontend.

**Status**: ✅ Complete (v3.0) — Production-Grade Architecture  
**Backend**: FastAPI + Uvicorn (port 8000)  
**Federated Learning**: Flower (flwr) over gRPC  
**Database**: SQLite (users, predictions, messages)

## 🎯 Project Goals & Achievement

### Primary Goals
- ✅ **Privacy-Preserving System**: No raw customer data shared between banks
- ✅ **Federated Evaluation**: Each bank uses its own trained model + global FedAvg models
- ✅ **Production Backend**: FastAPI with async endpoints, Pydantic validation, Swagger docs
- ✅ **Authentication & RBAC**: JWT tokens, bcrypt, 3 roles (Admin, Bank User, Analyst)
- ✅ **Distributed FL**: Flower server + clients over LAN gRPC
- ✅ **Explainable AI**: SHAP and permutation importance per prediction
- ✅ **Customer Messaging**: Template-based risk notifications in SQLite
- ✅ **Automated Testing**: 5 pytest test files with comprehensive coverage

## 📦 What's Included

### 1. Backend Application (`backend/`)
- **main.py**: FastAPI app with lifespan events, 6 router modules
- **auth/**: JWT login, registration, bcrypt hashing, RBAC dependencies
- **routes/**: banks, predictions, metrics, messages, XAI
- **services/**: ModelService (singleton), XAI Service (SHAP)
- **models/**: Pydantic schemas for all request/response types
- **database.py**: Async SQLAlchemy with 3 tables

### 2. Federated Learning (`federated/`)
- **flower_server.py**: FedAvg aggregation server (gRPC :8080)
- **flower_client.py**: NumPy client per bank with CLI args
- **network_config.yaml**: LAN deployment configuration

### 3. Machine Learning (`ml/` + `models/`)
- 12 pre-trained models (5 local MLP + 5 local KAN + 1 global MLP + 1 global KAN)
- 5 StandardScaler objects (one per bank)
- Per-bank metrics JSON files

### 4. Frontend (`frontend/`)
- Landing page, 5 bank dashboards, Global Bank, Dashboard, Messages
- Shared CSS (glassmorphism dark theme) and JS
- Chart.js integration for model comparison

### 5. Testing (`tests/`)
- 5 test files: API, prediction, scaling, FedAvg, validation
- pytest + pytest-asyncio + httpx async test client

### 6. Documentation
- README.md, QUICKSTART.md, ARCHITECTURE.md, Structure.md, Changes.md, Explain.md, and more

## 🏆 Key Features

### User Interface
- 🎨 **Premium Dark Theme**: Glassmorphism, animated particles, gradient accents
- 📊 **Model Dashboard**: Chart.js bar/line/radar charts with bank/model filtering
- 💬 **Messaging System**: Compose, template-fill, and browse message history
- 📱 **Responsive Layout**: Mobile-first responsive design

### Backend System
- ⚡ **FastAPI**: Async endpoints, auto Swagger docs, Pydantic validation
- 🔐 **JWT Auth**: Login, register, role-based access (Admin, Bank User, Analyst)
- 🗄️ **SQLite DB**: Users, prediction history, customer messages
- 🔎 **XAI**: SHAP KernelExplainer + permutation importance fallback
- 📈 **Auto-logging**: Every prediction saved with timestamp

### Federated Learning
- 🌸 **Flower Framework**: Production-grade FL over gRPC
- 🌐 **LAN-based**: No cloud costs — all communication on local network
- 🔄 **FedAvg Strategy**: Configurable rounds, min_clients, learning rate

### Machine Learning
- 🧠 **MLP Architecture**: 3-layer neural network (64-32-16) with Dropout
- 🌀 **KAN Architecture**: 2-layer B-spline network ([23,5,1])
- 📊 **Expanded Metrics**: Accuracy, AUC, Precision, Recall, F1, Confidence

## 📊 System Statistics

### Data
- **Total Records**: 30,000 (6,000 per bank)
- **Features per Customer**: 23
- **Class Distribution**: ~78% non-default, ~22% default

### Performance
- **Average Test Accuracy**: 81.10%
- **Average Test AUC**: 0.7351
- **API Latency**: ~5-10ms per prediction

## 🚀 Getting Started

```bash
# Install
pip install -r requirements.txt

# Run (single command — serves frontend + API)
python run.py

# Open: http://localhost:8000
# Swagger: http://localhost:8000/docs
# Dashboard: http://localhost:8000/dashboard.html
# Messages: http://localhost:8000/messages.html

# Tests
pytest tests/ -v

# Flower FL (separate terminals)
python federated/flower_server.py
python federated/flower_client.py --bank A --server 192.168.x.x:8080
```

## 🔐 Security

### Implemented (v3.0)
- ✅ JWT authentication with expiring tokens
- ✅ bcrypt password hashing
- ✅ Role-based access control (3 roles)
- ✅ Pydantic input validation
- ✅ CORS middleware
- ✅ Prediction audit logging

### For Production Deployment
- Add HTTPS/TLS certificates
- Rotate JWT secret key
- Add rate limiting
- Enable strict CORS origins
- Add API key management

## 🎉 Summary

This is a **complete, production-grade federated learning banking system** that:
- ✅ Demonstrates real privacy preservation with Flower FL
- ✅ Provides explainable AI with SHAP-based feature importance
- ✅ Includes secure JWT authentication with role-based access
- ✅ Offers interactive model comparison dashboards
- ✅ Supports customer messaging with risk-based templates
- ✅ Has comprehensive automated tests
- ✅ Runs entirely from `python run.py` — one command

**Perfect for**: Final year engineering projects, ML research, privacy-preserving AI demos, FinTech education.
