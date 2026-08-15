# 🚀 Federated Banking System — Quick Start Guide

Get the system running in **2 minutes**!

## Prerequisites
- Python 3.10 or higher
- pip (comes with Python)
- A web browser (Chrome, Firefox, Edge, etc.)

## Step 1: Install Dependencies (1 minute)

Open a terminal/command prompt in the project folder and run:

```bash
pip install -r requirements.txt
```

## Step 2: Start the Server (30 seconds)

```bash
python run.py
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
[OK] All models loaded (mode: pytorch_fl_kan)
[OK] Seeded default users: admin, analyst, bankA-bankE
[OK] FastAPI server ready
```

**Keep this terminal open while using the system!**

## Step 3: Open the Web Interface (30 seconds)

Open your browser and go to:
```
http://localhost:8000
```

That's it! FastAPI serves the frontend and API from the same port. No need for a separate HTTP server.

## ✅ Done!

You should now see the FedBankAI home page with:
- 5 bank selection cards + 1 unified Global Bank card
- Navigation links: Banks, MLP vs KAN, Architecture, **Dashboard**, **Messages**
- Performance metrics and feature descriptions

---

## 🔗 Key URLs

| URL | What It Is |
|-----|-----------|
| `http://localhost:8000` | Landing page — bank selection |
| `http://localhost:8000/docs` | **Swagger API docs** (interactive!) |
| `http://localhost:8000/dashboard.html` | MLP vs KAN comparison charts |
| `http://localhost:8000/messages.html` | Customer messaging system |
| `http://localhost:8000/redoc` | ReDoc API documentation |

---

## 📋 What You Can Do

### Browse Customers
1. Click on any bank (A, B, C, D, E) or enter the **Global Bank**
2. Login with any username/password (demo mode still works)
3. Browse available customers

### Check Multi-Bank Eligibility
1. Search for a customer by name
2. Click "Check Eligibility Across All Banks"
3. All 5 banks + 2 global models evaluate the same customer
4. Compare results, risk scores, and confidence levels

### Explore the Dashboard
1. Click **Dashboard** in the navigation bar
2. View interactive Chart.js charts (Accuracy, Precision/Recall, AUC, Radar)
3. Filter by bank or model type
4. Review the detailed metrics table

### Send Customer Messages
1. Click **Messages** in the navigation bar
2. Use quick templates: High Risk Alert, Credit Increase, Payment Reminder
3. Compose custom messages with risk level and model source
4. View message history with bank filtering

### Use the API (Swagger Docs)
1. Navigate to `http://localhost:8000/docs`
2. Try endpoints interactively — no Postman needed
3. Authenticate using the **Authorize** button with JWT token
4. Test predictions, messages, XAI explanations, and more

---

## 🔐 Default Login Credentials

| Username | Password | Role | Access |
|----------|----------|------|--------|
| admin | admin123 | Admin | Full access to all banks + user management |
| analyst | analyst123 | Global Analyst | Global metrics, all predictions, comparisons |
| banka | banka123 | Bank User | Bank A customers and predictions |
| bankb | bankb123 | Bank User | Bank B customers and predictions |
| bankc | bankc123 | Bank User | Bank C customers and predictions |
| bankd | bankd123 | Bank User | Bank D customers and predictions |
| banke | banke123 | Bank User | Bank E customers and predictions |

---

## 🔧 Troubleshooting

### "Cannot connect to server"
- Make sure `python run.py` is running in another terminal
- Check that you're using `http://` not `https://`
- Try `http://localhost:8000/api/health` in your browser

### "No customers found"
- Verify `data/Bank*_data.csv` files exist
- Check the terminal for model loading errors

### Port 8000 is already in use
Set an environment variable before running:
```bash
set FEDBANK_PORT=8001   # Windows
export FEDBANK_PORT=8001  # Linux/Mac
python run.py
```

### "Module not found" errors
```bash
pip install -r requirements.txt
```

---

## 🧪 Running Tests

```bash
pytest tests/ -v
```

Tests cover: API endpoints, prediction edge cases, scaler correctness, FedAvg aggregation, and response schema validation.

---

## 🌸 Running Flower Federated Learning (Optional)

For actual distributed FL training across multiple PCs on your LAN:

```bash
# Terminal 1 (Server PC):
python federated/flower_server.py

# Terminal 2+ (Client PCs):
python federated/flower_client.py --bank A --server 192.168.x.x:8080
python federated/flower_client.py --bank B --server 192.168.x.x:8080
```

---

## 📁 Key Files

| File | Purpose |
|------|---------| 
| `run.py` | Entry point — starts FastAPI on port 8000 |
| `backend/main.py` | FastAPI app with all route modules |
| `backend/config.py` | Centralized settings (ports, paths, JWT secret) |
| `backend/database.py` | SQLAlchemy models (Users, PredictionLog, Messages) |
| `frontend/` | All HTML, CSS, JS files (served by FastAPI) |
| `data/` | Bank CSVs and feature_names.json |
| `models/` | .pkl, .pt model weights and metrics |
| `federated/` | Flower server and client for LAN-based FL |
| `tests/` | pytest test suite (5 files) |
| `configs/` | model_config.json + network_config.yaml |

---

**Enjoy exploring the Federated Banking System! 🏦**
