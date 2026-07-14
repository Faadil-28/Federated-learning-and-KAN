# 📁 Project Structure — Code & Function Documentation

## Directory Overview

```
Federated Banking System Complete/
├── index.html                 # Main landing page (hub for all banks)
├── styles.css                 # Shared design system CSS (landing page)
├── bank-dashboard.css         # Shared dashboard CSS (all bank interfaces)
├── bank-shared.js             # Shared JavaScript logic (login, search, predictions)
├── GlobalBank_Interface.html   # Unified Global Bank dashboard (crimson theme)
├── BankA_Interface.html       # Bank A dashboard (blue theme)
├── BankB_Interface.html       # Bank B dashboard (green theme)
├── BankC_Interface.html       # Bank C dashboard (violet theme)
├── BankD_Interface.html       # Bank D dashboard (amber theme)
├── BankE_Interface.html       # Bank E dashboard (cyan theme)
├── app.py                     # Flask REST API backend
├── train_bank_models.py       # scikit-learn MLP training script
├── federated_train.py         # PyTorch federated training (MLP + KAN)
├── requirements.txt           # Python dependencies
├── model_config.json          # Model mode flag (sklearn or pytorch_fl_kan)
├── feature_names.json         # List of 23 feature names
├── all_bank_metrics.json      # Aggregated metrics for all banks
├── Bank{A-E}_data.csv         # Customer datasets (6,000 rows each)
├── Bank{A-E}_model.pkl        # scikit-learn MLP models
├── Bank{A-E}_scaler.pkl       # StandardScaler objects
├── Bank{A-E}_mlp_local.pt     # PyTorch local MLP model weights
├── Bank{A-E}_kan_local.pt     # PyTorch local KAN model weights
├── Bank{A-E}_metrics.json     # Per-bank performance metrics
├── global_fedavg_mlp.pt       # Global federated MLP weights
├── global_fedavg_kan.pt       # Global federated KAN weights
├── model/                     # KAN model cache directory
├── Explain.md                 # Technical & functional explanation
├── Structure.md               # This file — code documentation
├── Changes.md                 # Changelog of all modifications
├── README.md                  # Project overview & quick start
└── [other docs]               # Legacy documentation files
```

---

## 🖥️ Frontend Files

### `index.html` — Main Landing Page
**Purpose:** Central hub displaying all 5 banks, MLP vs KAN comparison, federated learning explanation, and getting started guide.

**Sections:**
- Hero with animated particle background
- Bank selection grid (5 cards with click navigation)
- MLP vs KAN comparison table with tabbed performance metrics
- Federated learning architecture visualization
- Privacy explanation cards
- Getting started guide

**Functions:** None (static page with minimal inline JS for tab switching and scroll animations)

### `styles.css` — Landing Page Design System
**Purpose:** CSS custom properties, glassmorphism effects, animations, typography, and responsive layout for the main page.

**Key CSS Variables:**
- `--bg-primary`, `--bg-glass`, `--border-glass` — Dark theme colors
- `--accent-blue/cyan/emerald/violet/amber` — Bank accent colors
- `--gradient-*` — Gradient presets per bank
- `--shadow-glow-*` — Glow effects

### `bank-dashboard.css` — Bank Dashboard Design System
**Purpose:** Shared styles for all 5 bank interface dashboards (login, navigation, search, results).

**Key Components:**
- `.login-container`, `.login-box` — Login page layout with backdrop blur
- `.dash-nav` — Sticky top navigation with status indicator
- `.search-card`, `.search-grid` — Customer search UI
- `.customer-card`, `.info-grid` — Customer profile display
- `.results-panel`, `.results-grid` — Eligibility results layout
- `.global-section` — Global federated model results
- `.result-card`, `.status-badge` — Individual bank prediction cards

### `bank-shared.js` — Shared Bank Logic
**Purpose:** Common JavaScript for all bank interfaces.

**Functions:**

| Function | Description |
|----------|-------------|
| `handleLogin(event)` | Validates form, hides login, shows dashboard |
| `logout()` | Resets UI state, shows login page |
| `searchCustomer()` | Searches `bankCustomers` array by name (case-insensitive partial match) |
| `displayCustomerInfo(customer, container)` | Renders customer profile card with 8 info fields |
| `checkCrossEligibility()` | Sends 23 features to `/api/predict`, shows loading overlay |
| `displayEligibilityResults(predictions)` | Renders local predictions grid + global federated section |

**Data Flow:**
```
User types name → searchCustomer() → bankCustomers.find()
  → displayCustomerInfo() → user clicks "Check Eligibility"
  → checkCrossEligibility() → POST /api/predict
  → displayEligibilityResults(predictions)
```

### `GlobalBank_Interface.html` — Unified Global Dashboard
**Purpose:** Combines the demo customer lists from all five bank nodes into a single, searchable cross-bank dashboard.

**Key features:**
- Color-coded source bank tag badge on each customer card (e.g. `Bank A`, `Bank B`, etc.)
- Theme styling override to a deep crimson/rose accent (`#e11d48`)
- Statistics grid displaying aggregate metrics (19 total demo records, 5 connected banks)
- Integrates seamlessly with the shared frontend styling and REST API calls

### `Bank{A-E}_Interface.html` — Individual Bank Dashboards
**Purpose:** Each file defines bank-specific theming (CSS variables) and the customer database array.

**Bank-specific elements:**
- CSS `--bank-accent` and `--bank-gradient` custom properties
- Background gradient colors
- Login glow colors
- `bankCustomers` array (bank-specific demo customers)

---

## 🔧 Backend Files

### `app.py` — Flask REST API (286 lines)
**Purpose:** Central prediction server that loads all models and serves predictions.

**Classes:**

| Class | Description |
|-------|-------------|
| `BankingMLP(nn.Module)` | PyTorch MLP with layers: 23→64→32→16→1, ReLU activation, Dropout(0.3) |

**Functions:**

| Function | Route | Method | Description |
|----------|-------|--------|-------------|
| `initialize()` | N/A | N/A | Loads all data, models, and scalers on startup |
| `get_banks()` | `/api/banks` | GET | Returns list of banks with customer counts |
| `get_bank_customers(bank_id)` | `/api/bank/<id>/customers` | GET | Returns first 20 customers of a bank |
| `get_customer_details(bank_id, customer_id)` | `/api/customer/<id>/<cid>` | GET | Returns full feature set of one customer |
| `predict_all_banks()` | `/api/predict` | POST | Runs 23 features through all models (5 local + 2 global) |
| `get_bank_metrics()` | `/api/bank-metrics` | GET | Returns accuracy/AUC/F1 for all banks |
| `health_check()` | `/api/health` | GET | Returns health status |
| `get_risk_level(prob)` | N/A | N/A | Maps probability → "Low/Medium/High Risk" |
| `get_risk_color(prob)` | N/A | N/A | Maps probability → hex color |

**Model Loading Logic:**
- Checks `model_config.json` for mode (`sklearn` or `pytorch_fl_kan`)
- If `pytorch_fl_kan`: loads `.pt` files for local MLP/KAN + global MLP/KAN
- If `sklearn`: loads `.pkl` files for scikit-learn MLPClassifier

### `train_bank_models.py` — scikit-learn Training (118 lines)
**Purpose:** Trains 5 independent MLPClassifier models (one per bank).

**Function:**

| Function | Description |
|----------|-------------|
| `train_bank_model(bank_name, data_file)` | Loads CSV, splits 80/20, scales with StandardScaler, trains MLPClassifier(64,32,16), saves model/scaler/metrics |

**Architecture:** `MLPClassifier(hidden_layer_sizes=(64, 32, 16), max_iter=500, learning_rate_init=0.001)`

### `federated_train.py` — Federated Learning Training (176 lines)
**Purpose:** Runs federated learning with both MLP and KAN architectures.

**Functions:**

| Function | Description |
|----------|-------------|
| `federated_averaging(global_model, local_models)` | Averages state_dict weights across all local models (FedAvg) |
| `train_mlp_local(model, train_loader, epochs, lr)` | Trains MLP locally with Adam optimizer and BCE loss |
| `train_kan_local(model, dataset, epochs)` | Trains KAN locally using LBFGS optimizer and MSE loss |
| `main()` | Orchestrates 3 federated rounds with 5 banks, saves all models |

**Federated Parameters:**
- Communication rounds: 3
- Local epochs per round: 2
- MLP optimizer: Adam (lr=0.001)
- KAN optimizer: LBFGS
- KAN architecture: width=[23, 5, 1], grid=5, k=3

---

## 📊 Data Files

| File | Description |
|------|-------------|
| `Bank{A-E}_data.csv` | 6,000 rows × 24 columns (23 features + 1 target) |
| `feature_names.json` | Array of 23 feature names used by models |
| `model_config.json` | `{"mode": "pytorch_fl_kan"}` — tells app.py which model type to load |
| `all_bank_metrics.json` | Array of 5 objects with train/test accuracy, AUC, precision, recall, F1 |
| `Bank{A-E}_metrics.json` | Individual bank metrics |

---

## 🚀 Deployment Architecture

### Frontend (Static Files)
Deploy to **Vercel**, **Netlify**, or **GitHub Pages**:
- `index.html`, `styles.css`
- `bank-dashboard.css`, `bank-shared.js`
- `BankA-E_Interface.html`

### Backend (Flask API)
Deploy to **Render**, **Railway**, or **AWS**:
- `app.py` (main server)
- All `.pt`, `.pkl`, `.csv`, `.json` data files
- `requirements.txt` for dependencies

**Note:** Update `API_URL` in `bank-shared.js` to point to the deployed backend URL instead of `localhost:5000`.
