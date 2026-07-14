# 🏦 FedBankAI — Federated Credit Risk Intelligence Network

A **federated learning system** that compares **MLP** (Multi-Layer Perceptron) and **KAN** (Kolmogorov-Arnold Network) architectures for credit default prediction across 5 independent banks — **plus a unified Global Bank** that combines customer databases without sharing raw data.

![Status](https://img.shields.io/badge/Status-Active-brightgreen) ![Banks](https://img.shields.io/badge/Banks-5%20%2B%20Global-blue) ![Models](https://img.shields.io/badge/Models-12-violet) ![Records](https://img.shields.io/badge/Records-30K+-orange)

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
- 🌐 **Unified Global Bank** — Browse and search combined demo customers across all 5 bank networks in one dashboard
- 🧠 **12 AI Models** — 5 local MLPs + 5 local KANs + 1 global MLP + 1 global KAN
- 🔒 **Privacy-Preserving** — Raw data never leaves the bank; only model weights are shared
- 🌐 **Federated Averaging (FedAvg)** — Aggregates knowledge from all banks
- 📊 **Cross-Bank Evaluation** — Check any customer's eligibility across all 5 banks simultaneously
- 🎨 **Premium Dark UI** — Glassmorphism, animations, responsive design
- 🚀 **Deployment-Ready** — Static frontend + Flask API backend

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Start the Backend
```bash
python app.py
```
The Flask API will start on `http://localhost:5000`.

### 3. Open the Frontend
Open `index.html` in your browser (or use a live server like VS Code Live Server).

### 4. Explore
1. Click any bank card or the **Global Bank** card to enter the bank's interface
2. Login with any username/password (demo mode)
3. Search for a customer by name
4. Click "Check Eligibility" to see cross-bank predictions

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
Frontend (Static HTML/CSS/JS)                 Backend (Flask API)
┌──────────────────────────┐                  ┌──────────────────┐
│  index.html              │                  │  app.py          │
│  GlobalBank_Interface    │───── API ───────▶│  /api/predict    │
│  BankA_Interface         │  (fetch POST)    │  /api/banks      │
│  BankB_Interface         │                  │  /api/bank-metrics│
│  BankC_Interface         │                  │                  │
│  BankD_Interface         │                  │  Models:         │
│  BankE_Interface         │                  │  - 5 Local MLPs  │
│                          │                  │  - 5 Local KANs  │
│  Shared:                 │                  │  - 1 Global MLP  │
│  - styles.css            │                  │  - 1 Global KAN  │
│  - bank-dashboard.css    │                  └──────────────────┘
│  - bank-shared.js        │
└──────────────────────────┘
```

---

## 📦 Deployment

### Frontend → Vercel / Netlify / GitHub Pages
Upload all `.html`, `.css`, and `.js` files as static assets.

### Backend → Render / Railway / AWS
1. Set the start command to `python app.py`
2. Include all `.pt`, `.pkl`, `.csv`, and `.json` files
3. Update `API_URL` in `bank-shared.js` to point to the deployed backend URL

---

## 📁 Project Structure

See [Structure.md](Structure.md) for complete code documentation with function tables and data flow diagrams.

## 📋 Changelog

See [Changes.md](Changes.md) for detailed change history.

## 📖 Technical Explanation

See [Explain.md](Explain.md) for:
- How federated learning works
- Global vs Local model differences
- Complete MLP vs KAN comparison and proof
- Privacy mechanisms
- FedAvg algorithm details

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | HTML5, CSS3 (Glassmorphism), Vanilla JS |
| Backend | Flask, Flask-CORS |
| ML Models | PyTorch (MLP, KAN), scikit-learn |
| Federated Learning | Custom FedAvg implementation |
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

## 📜 License

This project is for educational and research purposes, demonstrating federated learning concepts with MLP and KAN architectures.
