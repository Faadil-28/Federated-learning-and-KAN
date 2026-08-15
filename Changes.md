# 📋 Changes Log — Federated Banking System

All changes made to the project are documented below.

---

## v3.0 — Major Architecture Overhaul (2026-08-15)

### 🚀 Flask → FastAPI Migration
- **Replaced `app.py` (Flask)** with modular `backend/` package using **FastAPI**
- New entry point: `run.py` → runs uvicorn on port 8000
- Auto-generated **Swagger docs** at `/docs` and ReDoc at `/redoc`
- **Pydantic v2** schemas for all request/response validation
- Async endpoints with `uvicorn` ASGI server
- Static file serving via `FastAPI.StaticFiles` — no separate HTTP server needed

### 🔐 JWT Authentication & RBAC
- JWT token-based auth with `python-jose` and `bcrypt` password hashing
- 3 roles: **Admin**, **Bank User**, **Global Analyst**
- `require_role()` dependency factory for endpoint-level authorization
- Default seeded users on first startup: admin, analyst, bankA–bankE
- All auth endpoints: `/api/auth/login`, `/api/auth/register`, `/api/auth/users`

### 🌸 Flower Federated Learning
- **`federated/flower_server.py`** — FedAvg aggregation server over gRPC (port 8080)
- **`federated/flower_client.py`** — NumPy client per bank with CLI args (`--bank`, `--server`, `--epochs`)
- **`configs/network_config.yaml`** — LAN deployment config (rounds, min_clients, learning rate)
- Replaces the manual `federated_train.py` FedAvg loop with production-grade Flower framework

### 💬 Customer Messaging System
- New SQLite `messages` table via SQLAlchemy
- Template system: High Risk Alert, Credit Increase, Payment Reminder
- Auto-generate messages from model predictions
- **New frontend page: `frontend/messages.html`**
- API endpoints: `POST /api/messages`, `GET /api/messages`, `GET /api/messages/templates`, `POST /api/messages/auto-generate`

### 🔎 Explainable AI (XAI)
- **SHAP KernelExplainer** for sklearn models
- **Permutation importance** fallback for PyTorch models
- Top 10 feature contributions with risk direction (increases/decreases/neutral)
- API endpoint: `POST /api/explain/{bank_id}`
- `backend/services/xai_service.py` encapsulates all explanation logic

### 📊 Model Comparison Dashboard
- **New frontend page: `frontend/dashboard.html`**
- 4 interactive **Chart.js** charts: Accuracy bars, Precision/Recall grouped bars, AUC line, Radar
- Bank and model type filtering
- Detailed metrics table with highlighted best performer

### 📈 Expanded Metrics & Prediction History
- Predictions now include: accuracy, precision, recall, F1, AUC, confidence
- SQLite `prediction_log` table with auto-logging on every prediction
- API endpoint: `GET /api/predictions/history` with bank filtering

### 🗄️ SQLite Database
- **`fedbank.db`** auto-created on first startup
- Tables: `users`, `prediction_log`, `messages`
- Async SQLAlchemy with aiosqlite driver

### 📂 Project Restructure
- **Flat directory → modular structure:**
  - `backend/` — FastAPI routes, auth, services, schemas
  - `federated/` — Flower server + client
  - `ml/` — MLP model class (extracted from app.py)
  - `frontend/` — All HTML, CSS, JS files
  - `data/` — Bank CSVs + feature_names.json
  - `models/` — .pkl, .pt weights + metrics JSONs
  - `tests/` — pytest suite (5 test files)
  - `configs/` — model_config.json + network_config.yaml
- Updated all HTML files to reference `css/` and `js/` subdirectories
- Updated API_URL from `localhost:5000` to `localhost:8000`
- Added nav links for Dashboard and Messages to all pages

### ✅ Automated Testing Suite
- `tests/conftest.py` — Shared fixtures, async test client, sample features
- `tests/test_api.py` — Endpoint validation, auth flows, message CRUD
- `tests/test_prediction.py` — Valid/missing/empty/extra/extreme inputs
- `tests/test_scaling.py` — Scaler correctness and roundtrip tests
- `tests/test_fedavg.py` — Weight aggregation math verification
- `tests/test_validation.py` — Response schema and error format validation
- Framework: pytest + pytest-asyncio + httpx

### 📦 Updated Dependencies
- **Added:** fastapi, uvicorn, pydantic, python-jose, bcrypt, sqlalchemy, aiosqlite, flwr, shap, httpx, pytest-asyncio, pyyaml
- **Removed:** flask, flask-cors (legacy)
- **Preserved:** torch, pykan, scikit-learn, pandas, numpy, matplotlib

### What Was Preserved
- All `.csv` data files (copied to `data/`)
- All `.pt` and `.pkl` model/scaler files (copied to `models/`)
- All `.json` config/metrics files (copied to `models/` and `configs/`)
- All frontend HTML design and styling (moved to `frontend/`)
- Legacy `app.py`, `federated_train.py`, `train_bank_models.py` still present in root (archived)

---

## v2.1 — Global Bank Consolidated Dashboard (2026-07-12)

### 🌐 Unified Global Bank Dashboard
- **Created `GlobalBank_Interface.html`**: A consolidated dashboard aggregating all 19 demo customers from across all 5 bank nodes.
- **Implemented Source Tagging**: Added color-coded badges to search results displaying each customer's original node (e.g. `Bank A` through `Bank E`).
- **Updated Home Page Navigation**: Integrated a full-width crimson themed card for "Global Bank" in the main grid of `index.html`.
- **Modernized Documentation**: Updated all documentation files to reflect the new global bank dashboard.

---

## v2.0 — Complete Frontend Overhaul & Documentation (2026-04-23)

### 🎨 Frontend — Complete UI/UX Redesign

#### New Files Created
| File | Purpose |
|------|---------| 
| `styles.css` | Shared design system CSS — dark theme, glassmorphism, animations, responsive layout |
| `bank-dashboard.css` | Shared dashboard CSS for all 5 bank interfaces |
| `bank-shared.js` | Shared JavaScript for all bank interfaces — consolidates duplicate code |
| `Structure.md` | Code & function documentation for the entire project |
| `Changes.md` | This changelog file |

### Design System Changes
- **Theme:** Light blue gradients → Premium dark mode (`#0a0e1a` base)
- **Typography:** System fonts → Inter + JetBrains Mono (Google Fonts)
- **Effects:** Basic shadows → Glassmorphism with `backdrop-filter: blur()`
- **Animations:** Basic slide → Particle backgrounds, scroll-triggered animations, pulsing indicators
- **Layout:** Simple cards → CSS Grid with glass cards, risk bars, status badges
- **Responsiveness:** Basic → Full mobile-first responsive design

---

## v1.0 — Original Project
- 5 independent bank HTML interfaces with light-colored themes
- Flask backend with MLP and KAN model serving
- Federated training with FedAvg
- Basic explanation document
