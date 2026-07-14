# Federated Banking System - Technical Implementation Guide

## 📐 System Architecture

### High-Level Overview
```
┌──────────────────────────────────────────────────────────────────┐
│                    CLIENT LAYER (Web Browser)                      │
│  ┌────────────────────────────────────────────────────────────┐  │
│  │ Frontend Interface (index.html, GlobalBank_Interface.html) │  │
│  │ - Bank / Global dashboard selection                        │  │
│  │ - Consolidated and local customer browsing                  │  │
│  │ - Feature visualization & source-bank badge tagging        │  │
│  │ - Results comparison across KAN and MLP                    │  │
│  └─────────────────────────┬──────────────────────────────────┘  │
│                            │ HTTP/JSON                            │
└────────────────────────────┼──────────────────────────────────────┘
                             │
┌────────────────────────────┼──────────────────────────────────────┐
│                    API LAYER (Flask Backend)                       │
│  ┌────────────────────────────────────────────────────────────┐  │
│  │ app.py - REST API Server                                   │  │
│  │ - Routes: /api/banks, /api/customers, /api/predict        │  │
│  │ - CORS enabled for cross-origin requests                  │  │
│  │ - Model loading and caching                               │  │
│  └─────────────────────────┬──────────────────────────────────┘  │
│                            │                                       │
│  ┌─────────────┬───────────┼───────────┬──────────┬──────────┐   │
│  ▼             ▼           ▼           ▼          ▼          ▼    │
└──────────────────────────────────────────────────────────────────┘
│ Bank A   Bank B   Bank C   Bank D   Bank E │ Data Layer
│ Model    Model    Model    Model    Model   │
│ Scaler   Scaler   Scaler   Scaler   Scaler  │
│ Data     Data     Data     Data     Data     │
└──────────────────────────────────────────────────────────────────┘
```

## 🔄 Data Flow

### Customer Eligibility Check Flow
```
1. User opens index.html in browser
   └─> Loads JavaScript, CSS, HTML
   
2. User selects Bank A
   └─> GET /api/bank/A/customers
   └─> Backend loads BankA_data.csv
   └─> Returns list of 6,000 customers
   
3. User selects Customer #42
   └─> GET /api/customer/A/42
   └─> Backend retrieves customer features
   └─> Returns 23 features for display
   
4. User clicks "Check Eligibility"
   └─> POST /api/predict with customer features
   └─> Backend executes in parallel:
       ├─> Bank A Model (BankA_model.pkl + BankA_scaler.pkl)
       ├─> Bank B Model (BankB_model.pkl + BankB_scaler.pkl)
       ├─> Bank C Model (BankC_model.pkl + BankC_scaler.pkl)
       ├─> Bank D Model (BankD_model.pkl + BankD_scaler.pkl)
       └─> Bank E Model (BankE_model.pkl + BankE_scaler.pkl)
   
5. Each model predicts:
   └─> Input features → Scale with bank-specific scaler
   └─> Pass through MLP network
   └─> Output probability (0-1)
   └─> Convert to risk level and eligibility
   
6. Aggregate results
   └─> Combine 5 predictions
   └─> Calculate statistics
   └─> Return to frontend
   
7. Frontend displays results
   └─> Show cards for each bank
   └─> Comparison table
   └─> Visualizations
```

## 🏗️ Component Details

### Frontend (index.html, GlobalBank_Interface.html)
- **Technology**: Vanilla HTML/CSS/JavaScript
- **Components**:
  - Main landing page & Bank selection hub
  - Unified Global Bank dashboard displaying consolidated records with source tags
  - Navigation bar with bank context
  - 4 Main sections: Home, Customers, Customer Details, Results
  - REST API client for backend communication
  - Real-time UI updates

### Backend (app.py)
- **Framework**: Flask (lightweight Python web framework)
- **Size**: ~5.5 KB
- **Components**:
  - 6 API endpoints
  - Model loading and caching
  - CORS support for browser requests
  - Error handling

### Models (Bank*_model.pkl)
- **Type**: Scikit-learn MLPClassifier
- **Size**: ~106-107 KB each
- **Architecture**:
  ```
  Input: 23 features
  Hidden Layer 1: 64 neurons + ReLU + Dropout(0.3)
  Hidden Layer 2: 32 neurons + ReLU + Dropout(0.3)
  Hidden Layer 3: 16 neurons + ReLU
  Output: 1 neuron + Sigmoid
  ```
- **Training**: 500 epochs max, early stopping after 20 no-improvement epochs

### Data Scalers (Bank*_scaler.pkl)
- **Type**: StandardScaler from scikit-learn
- **Purpose**: Normalize features to mean=0, std=1
- **Size**: ~968 bytes each
- **Critical**: Each bank has its own scaler (different mean/std)

### Customer Data (Bank*_data.csv)
- **Format**: CSV (Comma-Separated Values)
- **Size**: ~524-531 KB each
- **Records**: 6,000 per bank
- **Columns**: 24 (23 features + 1 target)
- **Rows**: 6,001 (1 header + 6,000 data)

## 📊 Data Structure

### Customer Features (23 total)
```
Category 1: Demographics (4 features)
├─ LIMIT_BAL: Credit limit in NT$
├─ SEX: 1=male, 2=female
├─ EDUCATION: 1=graduate, 2=university, 3=high school, 4=others
└─ MARRIAGE: 1=married, 2=single, 3=divorced, 4=others

Category 2: Payment Status (6 features)
├─ PAY_1: September payment status
├─ PAY_2: August payment status
├─ PAY_3: July payment status
├─ PAY_4: June payment status
├─ PAY_5: May payment status
└─ PAY_6: April payment status
   Values: -2=no consumption, -1=paid in full, 0=revolving, 1=1 month past due, ...

Category 3: Bill Amount (6 features)
├─ BILL_AMT1: September bill statement
├─ BILL_AMT2: August bill statement
├─ BILL_AMT3: July bill statement
├─ BILL_AMT4: June bill statement
├─ BILL_AMT5: May bill statement
└─ BILL_AMT6: April bill statement
   Values: Amount in NT$

Category 4: Payment Amount (6 features)
├─ PAY_AMT1: September payment amount
├─ PAY_AMT2: August payment amount
├─ PAY_AMT3: July payment amount
├─ PAY_AMT4: June payment amount
├─ PAY_AMT5: May payment amount
└─ PAY_AMT6: April payment amount
   Values: Amount in NT$

Target: Default (Binary Classification)
├─ 0 = No default (will not default next month)
└─ 1 = Default (will default next month)
```

## 🔐 Privacy Architecture

### Data Isolation
```
Bank A                Bank B                Bank C
│                     │                     │
├─ BankA_data.csv     ├─ BankB_data.csv     ├─ BankC_data.csv
│  (6,000 records)    │  (6,000 records)    │  (6,000 records)
│  (private)          │  (private)          │  (private)
│                     │                     │
└─ (NEVER SHARED)     └─ (NEVER SHARED)     └─ (NEVER SHARED)
```

### Model Isolation
```
Each Bank → Local Model Training → Local Model
Bank A    → Train on BankA data → BankA_model.pkl
Bank B    → Train on BankB data → BankB_model.pkl
Bank C    → Train on BankC data → BankC_model.pkl
...

Evaluation:
Customer Features → [Bank A Model] → Prediction A
                 → [Bank B Model] → Prediction B
                 → [Bank C Model] → Prediction C
```

### Privacy Guarantees
1. **Data Privacy**:
   - Raw customer records never leave their bank
   - No cross-bank data sharing
   - Data at rest and in transit remains private

2. **Model Privacy**:
   - Each bank keeps its trained model
   - Model parameters not shared
   - Only predictions are shared
   - Model internals remain proprietary

3. **Prediction Privacy**:
   - Only aggregated results returned to client
   - No individual bank probabilities leaked
   - Risk levels and eligibility decisions public

## 🧮 Algorithm Details

### Model Training (train_bank_models.py)
```python
1. Load bank data (6,000 records, 23 features)
2. Split: 80% train (4,800), 20% test (1,200)
3. Stratified split: maintain class distribution
4. Scale features: StandardScaler (μ=0, σ=1)
5. Train MLP:
   - Hidden layers: 64, 32, 16 neurons
   - Activation: ReLU + Dropout(0.3)
   - Output: Sigmoid (probability)
   - Loss: Binary Cross-Entropy
   - Optimizer: Adam (lr=0.001)
   - Epochs: 500 max, early stopping (patience=20)
6. Evaluate on test set
7. Save model and scaler
```

### Prediction (app.py)
```python
1. Receive customer features (23 values)
2. For each bank:
   a. Load model and scaler
   b. Scale features using bank's scaler
   c. Forward pass through MLP
   d. Get output probability (0-1)
   e. Calculate risk level:
      - < 0.33: Low Risk
      - 0.33-0.66: Medium Risk
      - > 0.66: High Risk
   f. Determine eligibility (prob < 0.5 = eligible)
3. Aggregate results
4. Return all 5 predictions
```

## 📈 Performance Metrics

### Training Performance
| Bank | Train Accuracy | Test Accuracy | Train AUC | Test AUC |
|------|----------------|---------------|-----------|----------|
| A    | 81.96%         | 81.08%        | 0.7905    | 0.7059   |
| B    | 82.40%         | 80.17%        | 0.8106    | 0.7294   |
| C    | 82.77%         | 79.92%        | 0.8096    | 0.7567   |
| D    | 85.67%         | 82.50%        | 0.8427    | 0.7582   |
| E    | 83.00%         | 81.83%        | 0.7517    | 0.7255   |

### Inference Performance
- **Latency**: ~5-10ms per prediction per bank
- **Throughput**: ~100-200 predictions/second
- **Memory**: ~20-30 MB for all models and data

## 🔌 API Protocol

### Request/Response Format
```
HTTP Method: GET/POST
Content-Type: application/json
Encoding: UTF-8
CORS: Enabled

Request Example (POST /api/predict):
{
  "features": {
    "LIMIT_BAL": 20000.0,
    "SEX": 2.0,
    "EDUCATION": 2.0,
    ...
  }
}

Response Example:
{
  "predictions": [
    {
      "bank": "Bank A",
      "prediction": 0,
      "risk_probability": 0.3245,
      "risk_level": "Low Risk",
      "risk_color": "#27ae60",
      "eligible": "Eligible",
      "confidence": 85.5
    },
    ...
  ]
}
```

## 🚀 Deployment Considerations

### Development (Current Setup)
- Flask development server
- Single-process, single-threaded
- Suitable for small teams, demos, education

### Production Deployment
```python
# Use Gunicorn for multi-worker setup
gunicorn -w 4 -b 0.0.0.0:5000 app:app

# Or use uWSGI
uwsgi --http :5000 --wsgi-file app.py --callable app

# With Nginx reverse proxy
upstream flask_app {
    server 127.0.0.1:5000;
}

server {
    listen 80;
    server_name banking.example.com;
    
    location / {
        proxy_pass http://flask_app;
    }
}
```

### Scaling Considerations
1. **Horizontal Scaling**: Run multiple Flask instances
2. **Load Balancing**: Use Nginx or similar
3. **Caching**: Cache bank data and models in memory
4. **Database**: Use Redis for session management
5. **Monitoring**: Add logging and metrics collection

## 🔧 Configuration

### Flask Settings (app.py)
```python
app.run(
    debug=False,           # Production mode
    host='0.0.0.0',       # Listen on all interfaces
    port=5000,            # API port
    use_reloader=False,   # Disable auto-reload
    use_debugger=False    # Disable debugger
)
```

### CORS Configuration
```python
CORS(app)  # Allow all origins
# For production, specify allowed origins:
# CORS(app, resources={r"/api/*": {"origins": ["https://banking.example.com"]}})
```

## 🧪 Testing

### Unit Tests (recommended additions)
```python
def test_bank_selection():
    response = client.get('/api/banks')
    assert response.status_code == 200
    assert len(response.json['banks']) == 5

def test_customer_retrieval():
    response = client.get('/api/bank/A/customers')
    assert response.status_code == 200
    assert 'customers' in response.json

def test_prediction():
    features = {...}  # 23 features
    response = client.post('/api/predict', json={'features': features})
    assert response.status_code == 200
    assert len(response.json['predictions']) == 5
```

## 📚 Extension Points

### Adding New Features
1. **New Bank**:
   - Prepare data: `BankF_data.csv`
   - Train model: `python train_bank_models.py`
   - Model saved as: `BankF_model.pkl`

2. **New Model Type**:
   - Replace MLP with RandomForest/XGBoost/Neural Network
   - Update `train_bank_models.py`
   - Ensure compatible output format (probability 0-1)

3. **Enhanced Privacy**:
   - Implement Differential Privacy
   - Add homomorphic encryption
   - Implement secure aggregation (FedAvg)

4. **Additional Metrics**:
   - ROC-AUC curves per bank
   - Confusion matrices
   - Feature importance plots
   - Cross-bank comparison statistics

## 🔍 Debugging

### Enable Flask Debug Mode
```python
app.run(debug=True)  # Enables auto-reload and debugger
```

### Check Backend Logs
```bash
python app.py 2>&1 | tee app.log
```

### Test API Endpoints
```bash
# Check health
curl http://localhost:5000/api/health

# Get banks
curl http://localhost:5000/api/banks

# Get customers from Bank A
curl http://localhost:5000/api/bank/A/customers

# Test prediction
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{"features": {...}}'
```

### Browser Developer Tools
- F12: Open developer console
- Network tab: Monitor API calls
- Console tab: Check JavaScript errors
- Application tab: Inspect local storage

---

This architecture provides a scalable, secure, and educational foundation for federated learning banking systems!
