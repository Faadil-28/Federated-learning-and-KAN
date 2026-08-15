# 🏦 Federated Banking System — 5 Independent Bank Interfaces + 1 Unified Global Bank Interface

## 📋 Complete Guide

You now have **5 completely separate bank interfaces** with individual login systems, customer databases, and cross-bank eligibility checking — **plus a unified Global Bank interface** that aggregates all customer databases in one unified searchable view — all powered by **FastAPI**, **JWT auth**, and **Flower federated learning**.

---

## 🚀 Quick Start

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Start the Server
```bash
python run.py
```
Server will run at: `http://localhost:8000`
Swagger docs at: `http://localhost:8000/docs`

### Step 3: Open the Banks Hub
```
http://localhost:8000
```

This opens the FedBankAI dashboard with all 5 banks + Global Bank + Dashboard + Messages. Click any bank to enter!

---

## 🏦 Bank Details

### **Bank A — Global Finance Solutions**
- **File**: `frontend/BankA_Interface.html`
- **Theme**: Blue & Corporate
- **Logo**: 🏦
- **Customers**: 8 registered demo customers
  - John Smith (Age 35, Limit $50K)
  - Sarah Johnson (Age 42, Limit $75K)
  - Michael Brown (Age 38, Limit $100K)
  - Emily Davis (Age 31, Limit $60K)
  - David Wilson (Age 45, Limit $80K)
  - Jessica Martinez (Age 28, Limit $70K)
  - Robert Anderson (Age 50, Limit $90K)
  - Amanda Taylor (Age 33, Limit $55K)

**Try searching for**: "John Smith", "Sarah", "Michael", etc.

---

### **Bank B — TrustBank International**
- **File**: `frontend/BankB_Interface.html`
- **Theme**: Green & Trust
- **Logo**: 🌿
- **Customers**: 5 registered demo customers
  - Alice Johnson (Age 29, Limit $45K)
  - Thomas Wright (Age 48, Limit $95K)
  - Victoria Lopez (Age 36, Limit $65K)
  - Charles Lee (Age 55, Limit $110K)
  - Margaret Clark (Age 40, Limit $72K)

---

### **Bank C — Prime Banking Group**
- **File**: `frontend/BankC_Interface.html`
- **Theme**: Violet & Premium
- **Logo**: 💎
- **Customers**: 2 registered demo customers
  - Patricia Wilson (Age 44, Limit $85K)
  - Kenneth Garcia (Age 41, Limit $75K)

---

### **Bank D — Digital Finance Solutions**
- **File**: `frontend/BankD_Interface.html`
- **Theme**: Amber & Digital
- **Logo**: ⚡
- **Customers**: 2 registered demo customers
  - Daniel Rodriguez (Age 32, Limit $55K)
  - Laura Martinez (Age 37, Limit $68K)

---

### **Bank E — InnoBank**
- **File**: `frontend/BankE_Interface.html`
- **Theme**: Cyan & Innovation
- **Logo**: 🚀
- **Customers**: 2 registered demo customers
  - Jennifer Brown (Age 34, Limit $62K)
  - George Harris (Age 46, Limit $78K)

---

### **🌐 Global Bank — Federated Intelligence Hub**
- **File**: `frontend/GlobalBank_Interface.html`
- **Theme**: Crimson & Rose
- **Logo**: 🌐
- **Customers**: All 19 demo customers from all 5 banks combined
- **Features**: Color-coded source-bank badges, unified search, cross-bank predictions

---

## 🆕 New Pages (v3.0)

### **📊 Model Comparison Dashboard**
- **URL**: `http://localhost:8000/dashboard.html`
- **Features**: Interactive Chart.js charts, bank/model filtering, metrics table
- **Charts**: Accuracy bars, Precision/Recall, AUC line, Radar

### **💬 Customer Messaging**
- **URL**: `http://localhost:8000/messages.html`
- **Features**: Template system, compose form, message history
- **Templates**: High Risk Alert, Credit Increase, Payment Reminder

### **📋 Swagger API Docs**
- **URL**: `http://localhost:8000/docs`
- **Features**: Interactive endpoint testing, JWT authorization

---

## 🔐 Authentication (v3.0)

All API endpoints now support JWT authentication. Default credentials:

| Username | Password | Role | Access |
|----------|----------|------|--------|
| admin | admin123 | Admin | Everything |
| analyst | analyst123 | Global Analyst | All metrics and predictions |
| banka–banke | bank{x}123 | Bank User | Own bank only |

---

## 📊 What You See in Each Bank

When you enter a bank, you'll find:

1. **Login Screen** — Glassmorphism login with bank-themed gradient
2. **Customer Search** — Type a name, search across demo customers
3. **Customer Profile** — Full 23-feature financial profile
4. **Eligibility Results** — 7 predictions (5 local + 2 global) with:
   - Risk probability (0–100%)
   - Risk level (Low/Medium/High)
   - Confidence score
   - Accuracy, Precision, Recall, F1, AUC per model

---

## 🔧 Technical Details

### API Endpoints Used by Bank Interfaces
```
GET  /api/bank/{id}/customers    → Load customer list
GET  /api/customer/{bank}/{id}   → Load 23-feature profile
POST /api/predict                → Run all 7 models
POST /api/explain/{bank_id}      → Get SHAP feature explanations
```

### Frontend Architecture
```
frontend/
├── index.html                 # Main hub
├── dashboard.html             # Chart.js dashboard
├── messages.html              # Messaging system
├── GlobalBank_Interface.html  # Unified view
├── Bank{A-E}_Interface.html   # Individual banks
├── css/
│   ├── styles.css             # Landing page styles
│   └── bank-dashboard.css     # Bank dashboard styles
└── js/
    └── bank-shared.js         # Shared logic (API_URL: port 8000)
```

All files served by FastAPI StaticFiles middleware — no separate HTTP server needed!
