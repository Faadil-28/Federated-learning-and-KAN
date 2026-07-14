# 🚀 Federated Banking System - Quick Start Guide

Get the system running in **3 minutes**!

## Prerequisites
- Python 3.8 or higher
- pip (comes with Python)
- A web browser (Chrome, Firefox, Safari, etc.)

## Step 1: Install Dependencies (1 minute)

Open a terminal/command prompt in the project folder and run:

```bash
pip install flask flask-cors pandas numpy scikit-learn
```

## Step 2: Start the Backend Server (30 seconds)

```bash
python app.py
```

You should see:
```
✓ All bank data and models loaded successfully!
 * Running on http://0.0.0.0:5000
```

**Keep this terminal open while using the system!**

## Step 3: Open the Web Interface (30 seconds)

### Option A: Using Python HTTP Server (Recommended)

Open a **NEW** terminal in the project folder and run:

```bash
python -m http.server 8000
```

Then open your browser and go to:
```
http://localhost:8000/index.html
```

### Option B: Direct Browser Access

Simply open `index.html` directly in your browser (may have limitations)

## ✅ Done!

You should now see the Federated Banking System home page with:
- 5 bank selection cards + 1 unified Global Bank card
- Bank performance metrics
- Feature descriptions

## 📋 What You Can Do

### Browse Customers
1. Click on any bank (A, B, C, D, E) or enter the **Global Bank**
2. Browse available customers (showing credit limit, age, default status, and source bank when inside Global Bank)

### View Customer Details
1. Click on a customer
2. See all 23 financial features

### Check Multi-Bank Eligibility
1. Click "Check Eligibility Across All Banks"
2. All 5 banks evaluate the same customer
3. Compare results and risk scores

## 🎯 Example Workflow

```
Home Page
    ↓
Select Bank A
    ↓
Select Customer #5
    ↓
View full customer details
    ↓
Click "Check Eligibility"
    ↓
See predictions from all 5 banks
    ↓
Notice differences between banks (based on different training data)
```

## 🔧 Troubleshooting

### "Cannot connect to server"
- Make sure `python app.py` is running in another terminal
- Check that you're using `http://` not `https://`
- Try `http://localhost:5000/api/health` in your browser

### "No customers found"
- Verify all `Bank*_data.csv` files are in the project folder
- Check the terminal where Flask is running for errors

### Port 5000 is already in use
Change the port in `app.py` (last line):
```python
app.run(debug=False, host='0.0.0.0', port=5001)  # Use 5001 instead
```
Also update API_URL in `index.html` if needed

## 📁 Files Included

| File | Purpose |
|------|---------|
| `app.py` | Backend Flask server |
| `index.html` | Web interface (landing page) |
| `GlobalBank_Interface.html` | Global Bank web interface |
| `train_bank_models.py` | Script to train new models (optional) |
| `Bank*_data.csv` | Customer data for each bank |
| `Bank*_model.pkl` | Trained ML models |
| `Bank*_scaler.pkl` | Feature scalers |
| `Bank*_metrics.json` | Model performance metrics |
| `feature_names.json` | List of 23 features |

## 🎓 Understanding the Results

When you check eligibility across banks:

- **Risk Probability**: 0-100% chance of default
  - 0-33%: Low Risk (Green) → Likely Eligible
  - 33-66%: Medium Risk (Orange) → Maybe Eligible
  - 66-100%: High Risk (Red) → Likely Not Eligible

- **Different Results**: Each bank has a different model trained on different data
  - Bank A might say: Eligible (Low Risk)
  - Bank B might say: Not Eligible (High Risk)
  - This shows how federated learning works!

## 🔐 Privacy Features

This system demonstrates:
- ✅ Each bank keeps its own customer data (6,000 records per bank)
- ✅ No raw data is shared between banks
- ✅ Each bank uses only its own trained model
- ✅ Different models = different predictions = privacy preserved

## 📊 System Architecture

```
You Open Browser
    ↓
Frontend sends customer data
    ↓
Backend receives request
    ↓
Each Bank's Model evaluates
    ↓
5 different predictions returned
    ↓
You see comparison
```

## 🚀 Next Steps

1. **Explore the data**: Try different customers from different banks
2. **Compare results**: See how banks differ in their assessments
3. **Understand privacy**: Notice how data stays in each bank
4. **Read README.md**: Full technical documentation

## 🎯 Key Learning Points

- **Federated Learning**: Multiple parties train models without sharing raw data
- **Privacy-Preserving ML**: Banks can collaborate while keeping data private
- **Model Diversity**: Same customer, different models = different predictions
- **Real-World Banking**: Demonstrates actual federated banking scenarios

## 📞 Need Help?

1. Check the full **README.md** for detailed documentation
2. Review **API endpoints** documentation
3. Check browser console (F12) for error messages
4. Verify all files are in the project folder

---

**Enjoy exploring the Federated Banking System! 🏦**
