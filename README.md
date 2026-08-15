# 🏦 FedBankAI — Federated Credit Risk Intelligence Network

A **production-grade federated learning system** that compares **MLP** (Multi-Layer Perceptron) and **KAN** (Kolmogorov-Arnold Network) architectures for credit default prediction across 5 independent banks — powered by **FastAPI**, **Flower FL**, **JWT authentication**, **SHAP explainability**, and a unified Global Bank dashboard.

![Status](https://img.shields.io/badge/Status-Active-brightgreen) ![Banks](https://img.shields.io/badge/Banks-5%20%2B%20Global-blue) ![Models](https://img.shields.io/badge/Models-12-violet) ![Records](https://img.shields.io/badge/Records-30K+-orange) ![Backend](https://img.shields.io/badge/Backend-FastAPI-009688) ![FL](https://img.shields.io/badge/Federated-Flower-FF6F00)

---

## 🎯 What This Project Proves

> **KAN (Kolmogorov-Arnold Network) is more efficient and reliable than MLP for credit risk assessment in federated learning settings.**

| Aspect | MLP | KAN |
|--------|-----|-----|
| Activation Functions | Fixed (ReLU) | **Learnable B-splines** |
| Interpretability | Black box | **Visualizable functions** |
| Non-linear Modeling | Needs many layers | **2 layers sufficient** |
| Mathematical Basis | Universal Approximation | **Kolmogorov-Arnold Theorem** |
| Federated Efficiency | Standard | **Enhanced** |

See [Explain.md](Explain.md) for the complete proof and technical deep-dive.

---

## ✨ Features

- 🏦 **5 Independent Banks** — Each with unique branding, 6,000 customers, and local models
- 🌐 **Unified Global Bank** — Browse and search combined demo customers across all 5 bank networks
- 🧠 **12 AI Models** — 5 local MLPs + 5 local KANs + 1 global MLP + 1 global KAN
- 🔒 **Privacy-Preserving** — Raw data never leaves the bank; only model weights are shared
- 🌸 **Flower Federated Learning** — Production-grade FL over LAN via gRPC (replaces custom FedAvg scripts)
- ⚡ **FastAPI Backend** — Async API with auto-generated Swagger docs, Pydantic validation
- 🔐 **JWT Authentication & RBAC** — Admin, Bank User, and Global Analyst roles with bcrypt hashing
- 💬 **Customer Messaging** — Template-based risk notifications stored in SQLite
- 🔎 **Explainable AI (XAI)** — SHAP and permutation importance for per-prediction explanations
- 📊 **Model Comparison Dashboard** — Interactive Chart.js charts comparing MLP vs KAN metrics
- 📈 **Prediction History** — All predictions auto-logged to SQLite with timestamps
- ✅ **Automated Testing** — 5 pytest test files covering API, predictions, scaling, FedAvg, and validation
- 🎨 **Premium Dark UI** — Glassmorphism, animations, responsive design

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- pip

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Start the Backend
```bash
python run.py
```
FastAPI launches on `http://localhost:8000` — frontend, API, and Swagger docs all served from one process.

### 3. Open the Application
| URL | What You'll See |
|-----|-----------------|
| `http://localhost:8000` | Landing page with bank selection |
| `http://localhost:8000/docs` | Swagger API documentation |
| `http://localhost:8000/dashboard.html` | MLP vs KAN comparison charts |
| `http://localhost:8000/messages.html` | Customer messaging system |

### 4. Default Login Credentials
| Username | Password | Role |
|----------|----------|------|
| admin | admin123 | Admin |
| analyst | analyst123 | Global Analyst |
| banka | banka123 | Bank A User |
| bankb–banke | bank{x}123 | Bank B–E Users |

### Sample Customers to Try
| Bank / Dashboard | Customer Name |
|------------------|--------------| 
| **Global Bank** | *Any of the customers listed below* |
| Bank A | John Smith, Sarah Johnson, Michael Brown, Emily Davis |
| Bank B | Alice Johnson, Thomas Wright, Victoria Lopez |
| Bank C | Patricia Wilson, Kenneth Garcia |
| Bank D | Daniel Rodriguez, Laura Martinez |
| Bank E | Jennifer Brown, George Harris |

---

## 🏗️ Architecture

```
Frontend (Served by FastAPI)              Backend (FastAPI + Flower)
┌──────────────────────────┐             ┌─────────────────────────────┐
│  frontend/               │             │  backend/main.py            │
│  ├── index.html          │── API ─────▶│  ├── /api/predict           │
│  ├── dashboard.html      │ (fetch)     │  ├── /api/banks             │
│  ├── messages.html       │             │  ├── /api/auth/login        │
│  ├── GlobalBank_Interface│             │  ├── /api/messages          │
│  ├── Bank{A-E}_Interface │             │  ├── /api/explain/{bank}    │
│  ├── css/ & js/          │             │  ├── /api/predictions/history│
│  └── (auto-served)       │             │  └── /docs (Swagger)        │
└──────────────────────────┘             ├─────────────────────────────┤
                                         │  Models:                    │
    Flower FL (LAN gRPC :8080)           │  - 5 Local MLPs + 5 KANs   │
    ┌──────────────────────┐             │  - 1 Global MLP + 1 KAN    │
    │ federated/           │             │  Auth: JWT + bcrypt         │
    │ ├── flower_server.py │◄────────────│  DB: SQLite (fedbank.db)    │
    │ └── flower_client.py │             │  XAI: SHAP + Permutation   │
    └──────────────────────┘             └─────────────────────────────┘
```

---

## 📁 Project Structure

```
federated-banking/
├── backend/               # FastAPI backend (routes, auth, services, schemas)
│   ├── main.py            # App entry point with lifespan events
│   ├── config.py          # Centralized configuration
│   ├── database.py        # SQLAlchemy models (Users, PredictionLog, Messages)
│   ├── auth/              # JWT auth, bcrypt, RBAC dependencies
│   ├── routes/            # API route modules (banks, predictions, metrics, messages, xai)
│   ├── services/          # Model service (loading, inference), XAI service (SHAP)
│   └── models/            # Pydantic request/response schemas
├── federated/             # Flower FL server + client
├── ml/                    # MLP model class
├── frontend/              # Static HTML/CSS/JS (served by FastAPI)
├── data/                  # Bank CSVs + feature_names.json
├── models/                # .pkl, .pt weights + metrics JSONs
├── tests/                 # pytest suite (5 test files)
├── configs/               # model_config.json + network_config.yaml
├── run.py                 # Entry point: python run.py
└── requirements.txt       # Updated dependencies
```

See [Structure.md](Structure.md) for complete code documentation with function tables and data flow diagrams.

---

## 📦 Deployment

### Single-Process (Development)
```bash
python run.py  # Serves frontend + API on port 8000
```

### Production
```bash
uvicorn backend.main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Flower FL (LAN Deployment)
```bash
# Server PC:
python federated/flower_server.py

# Client PCs (one per bank):
python federated/flower_client.py --bank A --server 192.168.x.x:8080
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------| 
| Backend | **FastAPI**, Uvicorn, Pydantic v2 |
| Auth | **JWT** (python-jose), **bcrypt** |
| Database | **SQLite** + SQLAlchemy (async) |
| ML Models | **PyTorch** (MLP, KAN), scikit-learn |
| Federated Learning | **Flower (flwr)** with FedAvg over gRPC |
| XAI | **SHAP**, Permutation Importance |
| Frontend | HTML5, CSS3 (Glassmorphism), Vanilla JS, Chart.js |
| Testing | **pytest**, pytest-asyncio, httpx |
| KAN Library | pykan |
| Data | UCI Credit Card Default Dataset |

---

## 📊 Model Performance

| Bank | Test Accuracy | AUC | Precision | F1 Score |
|------|:------------:|:---:|:---------:|:--------:|
| Bank A | 81.1% | 0.706 | 65.8% | 0.398 |
| Bank B | 80.2% | 0.729 | 62.2% | 0.449 |
| Bank C | 79.9% | 0.757 | 64.5% | 0.479 |
| Bank D | 82.5% | 0.758 | 60.9% | 0.475 |
| Bank E | 81.8% | 0.725 | 60.7% | 0.476 |

---

## 🧪 Running Tests

```bash
pytest tests/ -v
```

5 test files covering: API endpoints, prediction edge cases, scaler correctness, FedAvg math, and response schema validation.

---

## 📋 Changelog

See [Changes.md](Changes.md) for detailed change history.

## 📖 Technical Explanation

See [Explain.md](Explain.md) for federated learning mechanics, MLP vs KAN proof, and privacy architecture.

---

## 📜 License

This project is for educational and research purposes, demonstrating federated learning concepts with MLP and KAN architectures.
