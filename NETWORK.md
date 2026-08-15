# 🌐 Federated Banking System — Network & Multi-Device Guide

How to connect multiple devices on your LAN to run true distributed federated learning.

---

## 📋 Overview

The Federated Banking System supports **real multi-device federated learning** over your local network (LAN). One PC acts as the **server** (aggregator + API backend), and other PCs act as **bank clients** that train models locally and send only model weights — never raw data.

```text
        YOUR LOCAL NETWORK (Wi-Fi / Router / LAN)
┌──────────────────────────────────────────────────────┐
│                                                      │
│  🖥️ SERVER PC (e.g., 192.168.29.105)                 │
│  ├── FastAPI backend (:8000) — serves API & frontend │
│  └── Flower FL server (:8080) — aggregates weights   │
│                                                      │
│  💻 CLIENT PC 1 (e.g., 192.168.29.101)               │
│  └── python federated/flower_client.py --bank A      │
│                                                      │
│  💻 CLIENT PC 2 (e.g., 192.168.29.102)               │
│  └── python federated/flower_client.py --bank B      │
│                                                      │
│  📱 MOBILE PHONE (Browser)                           │
│  └── Opens http://192.168.29.105:8000                │
│                                                      │
└──────────────────────────────────────────────────────┘
```

---

## 🔢 Device Limits

| Component | Minimum | Recommended | Maximum |
|-----------|---------|-------------|---------|
| **Server** | 1 (required) | 1 | 1 |
| **FL Clients** | 2 | 5 (one per bank) | 5 |
| **Web Viewers** | 0 | Any | Unlimited |
| **Total devices** | 3 | 6 | Unlimited browsers |

- You need **at least 2 FL clients** for federated averaging to work (averaging 1 model is meaningless).
- Any device with a browser can view the dashboard — no limit.
- You can run multiple clients on the **same PC** in separate terminals for testing if you don't have enough physical computers.

---

## 📥 Setup Instructions: Server vs Client

### 🖥️ 1. Setting up the SERVER PC (The Coordinator)

The server is the central coordinator. It needs the **full project folder**.

**What to do on the Server PC:**
1. Keep the entire downloaded project folder as is.
2. Open a terminal in the project root folder.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Find the Server's LAN IP address (e.g., `192.168.29.105`):
   - Windows: Run `ipconfig` and look for "IPv4 Address".
   - Mac/Linux: Run `ifconfig` or `ip addr show`.
5. Open two terminals to start the services:

   **Terminal 1 (Starts Web UI + API):**
   ```bash
   python run.py
   ```
   *(If your mobile phone cannot access the dashboard later, open an Admin PowerShell on Windows and run: `netsh advfirewall firewall add rule name="FedBankAI-API" dir=in action=allow protocol=TCP localport=8000`)*

   **Terminal 2 (Starts FL Aggregator):**
   ```bash
   python federated/flower_server.py
   ```

---

### 💻 2. Setting up a CLIENT PC (The Bank Node)

Each Client PC represents a single bank. It only needs a **subset** of the project files to protect privacy. 
**CRITICAL: The folder structure must be exactly preserved** because the client script looks for files in specific relative directories (like `../ml/mlp.py` and `../data/`).

**What to do on the Client PC (e.g., for Bank A):**

1. Create a new empty folder on the Client PC, for example: `BankA_Node`.
2. Inside `BankA_Node`, recreate this **exact folder structure** by copying the necessary folders and files from the original project:

```text
BankA_Node/
├── federated/
│   ├── __init__.py
│   └── flower_client.py       <-- The FL client script
├── ml/
│   ├── __init__.py
│   └── mlp.py                 <-- MLP model architecture
├── data/
│   ├── feature_names.json     <-- Needed for feature mapping
│   └── BankA_data.csv         <-- ONLY Bank A's data!
├── models/
│   ├── BankA_scaler.pkl       <-- ONLY Bank A's scaler
│   ├── BankA_mlp_local.pt     <-- ONLY Bank A's MLP weights
│   └── BankA_kan_local.pt     <-- ONLY Bank A's KAN weights
├── configs/
│   └── model_config.json      <-- Needed to know which mode to run
└── requirements.txt
```

> **Privacy Check:** Notice how Bank A's PC *never* receives Bank B's CSV data. The data remains completely isolated. The FL client script is safely stored inside the `federated/` directory just like in the original project.

3. Open a terminal in the **root** of the `BankA_Node` folder.
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Run the client script, pointing it to the Server PC's IP address:
   ```bash
   # Run from the BankA_Node root directory!
   python federated/flower_client.py --bank A --server 192.168.29.105:8080 --epochs 2
   ```
   *(Make sure to replace `192.168.29.105` with your actual Server IP).*

---

### 📱 3. Setting up Browser-Only Viewers (Phones / Tablets)

These devices don't need any files. Make sure they are connected to the **same Wi-Fi network** as the Server PC.

1. Open any web browser (Chrome, Safari, Firefox).
2. Type the Server PC's IP address and port 8000 directly into the URL bar. **You MUST include `http://`** so your phone does not try to use a secure `https://` connection which will fail.

```text
http://192.168.29.105:8000
```

---

## 🔄 How Federated Learning Works Across Devices

### What Happens During Training

```text
Round 1 of 3:
┌────────────────────────────────────────────────────────────────┐
│                                                                │
│  1. Server sends current GLOBAL MODEL WEIGHTS to all clients  │
│     (gRPC message: ~80KB of float numbers)                    │
│                                                                │
│  2. Each client:                                               │
│     a. Receives global weights                                 │
│     b. Loads its LOCAL DATA (never shared!)                    │
│     c. Trains the model for 2 epochs on local data            │
│     d. Sends UPDATED WEIGHTS back to server                   │
│     (Only ~80KB of numbers — NOT the 6,000 customer rows!)   │
│                                                                │
│  3. Server:                                                    │
│     a. Collects weights from all clients                       │
│     b. Averages them (FedAvg algorithm)                       │
│     c. Updates the global model                                │
│     d. Sends new global weights for next round                │
│                                                                │
└────────────────────────────────────────────────────────────────┘
```

### What is NEVER Shared
| Data | Shared? | Stays on |
|------|---------|----------|
| Customer names, IDs | ❌ Never | Client PC |
| Raw CSV data rows | ❌ Never | Client PC |
| Individual transactions | ❌ Never | Client PC |
| Model weights (numbers) | ✅ Yes | Transmitted via gRPC |
| Aggregated global model | ✅ Yes | Server → all clients |

### What is MLP vs KAN in This Context?

Both **MLP** (Multi-Layer Perceptron) and **KAN** (Kolmogorov-Arnold Network) are neural network architectures that can be federated:

| Aspect | MLP | KAN |
|--------|-----|-----|
| **What's shared** | Weight matrices (~80KB) | B-spline coefficients (~2MB) |
| **Training speed** | Fast (Adam optimizer) | Slower (LBFGS optimizer) |
| **Network bandwidth** | Lower | Higher |
| **Interpretability** | Black box | Visualizable B-splines |
| **Best for** | Quick federation rounds | When explainability matters |

The server aggregates both MLP and KAN weights separately — producing two global models:
- `global_fedavg_mlp.pt` — Average of all bank MLPs
- `global_fedavg_kan.pt` — Average of all bank KANs

---

## ❓ FAQ

### Q: Can I run everything on one PC for testing?
**A:** Yes! Just keep the whole project intact and open 3+ terminals in the project root:
```bash
# Terminal 1: API server
python run.py

# Terminal 2: FL server
python federated/flower_server.py

# Terminal 3: Client A
python federated/flower_client.py --bank A --server localhost:8080

# Terminal 4: Client B
python federated/flower_client.py --bank B --server localhost:8080
```

### Q: What if I get "ModuleNotFoundError" or "File Not Found" on the Client PC?
**A:** This happens if you didn't preserve the exact folder structure or if you run the script from inside the `federated/` folder. You must open your terminal in the parent folder (e.g., `BankA_Node/`) and run `python federated/flower_client.py`.

### Q: Do I need internet access?
**A:** No! Everything runs over your local network (LAN). No cloud, no internet needed. All communication is via your Wi-Fi router or Ethernet switch.

### Q: How do other devices see the prediction results?
**A:** The **server PC** runs the FastAPI backend, which serves the web dashboard. Any device on the same network can open `http://SERVER_IP:8000` in a browser to view predictions, metrics, and comparisons — without installing anything.
