from flask import Flask, jsonify, request
from flask_cors import CORS
import pandas as pd
import numpy as np
import pickle
import json
import os
import torch
import torch.nn as nn
try:
    from kan import KAN
except ImportError:
    KAN = None

app = Flask(__name__)
CORS(app)

# Load bank data and models
BANKS = ['A', 'B', 'C', 'D', 'E']
bank_data = {}
bank_models_mlp = {}
bank_models_kan = {}
global_models = {}
bank_scalers = {}
feature_names = None
MODEL_MODE = 'sklearn' # Default

class BankingMLP(nn.Module):
    def __init__(self, input_size=23):
        super(BankingMLP, self).__init__()
        self.layers = nn.Sequential(
            nn.Linear(input_size, 64),
            nn.ReLU(),
            nn.Dropout(0.3),
            nn.Linear(64, 32),
            nn.ReLU(),
            nn.Dropout(0.3),
            nn.Linear(32, 16),
            nn.ReLU(),
            nn.Linear(16, 1),
            nn.Sigmoid()
        )
    
    def forward(self, x):
        return self.layers(x)

# Initialize
def initialize():
    """Load all bank data and models"""
    global bank_data, bank_models_mlp, bank_models_kan, global_models, bank_scalers, feature_names, MODEL_MODE
    
    # Load feature names
    with open('feature_names.json', 'r') as f:
        feature_names = json.load(f)
    
    # Check if we should use PyTorch Federated models
    if os.path.exists('model_config.json'):
        with open('model_config.json', 'r') as f:
            config = json.load(f)
            if config.get('mode') == 'pytorch_fl_kan':
                MODEL_MODE = 'pytorch_fl_kan'

    # Load data and models for each bank
    for bank in BANKS:
        bank_name = f'Bank{bank}'
        
        # Load data
        bank_data[bank] = pd.read_csv(f'{bank_name}_data.csv')
        
        # Load scaler
        with open(f'{bank_name}_scaler.pkl', 'rb') as f:
            bank_scalers[bank] = pickle.load(f)
            
        if MODEL_MODE == 'pytorch_fl_kan':
            # Load PyTorch Local Models
            mlp = BankingMLP(len(feature_names))
            mlp.load_state_dict(torch.load(f'{bank_name}_mlp_local.pt'))
            mlp.eval()
            bank_models_mlp[bank] = mlp
            
            if KAN:
                kan_model = KAN(width=[len(feature_names), 5, 1], grid=5, k=3)
                kan_model.load_state_dict(torch.load(f'{bank_name}_kan_local.pt'))
                kan_model.eval()
                bank_models_kan[bank] = kan_model
        else:
            # Load original scikit-learn model
            with open(f'{bank_name}_model.pkl', 'rb') as f:
                bank_models_mlp[bank] = pickle.load(f)

    # Load Global Federated Models if in PyTorch mode
    if MODEL_MODE == 'pytorch_fl_kan':
        g_mlp = BankingMLP(len(feature_names))
        g_mlp.load_state_dict(torch.load('global_fedavg_mlp.pt'))
        g_mlp.eval()
        global_models['MLP'] = g_mlp
        
        if KAN:
            g_kan = KAN(width=[len(feature_names), 5, 1], grid=5, k=3)
            g_kan.load_state_dict(torch.load('global_fedavg_kan.pt'))
            g_kan.eval()
            global_models['KAN'] = g_kan
    
    print(f"[OK] All bank data and models loaded successfully! (Mode: {MODEL_MODE})")

@app.route('/api/banks', methods=['GET'])
def get_banks():
    """Get list of all banks"""
    return jsonify({
        'banks': [{'id': bank, 'name': f'Bank {bank}', 'customers': len(bank_data[bank])} 
                  for bank in BANKS]
    })

@app.route('/api/bank/<bank_id>/customers', methods=['GET'])
def get_bank_customers(bank_id):
    """Get list of customers in a bank"""
    if bank_id not in bank_data:
        return jsonify({'error': 'Invalid bank ID'}), 400
    
    df = bank_data[bank_id]
    customers = []
    
    for idx in df.index[:20]:  # Return first 20 customers
        customer = {
            'id': int(idx),
            'limit_bal': float(df.loc[idx, 'LIMIT_BAL']),
            'age': float(df.loc[idx, 'AGE']),
            'default_status': int(df.loc[idx, 'default'])
        }
        customers.append(customer)
    
    return jsonify({'bank': f'Bank {bank_id}', 'customers': customers})

@app.route('/api/customer/<bank_id>/<int:customer_id>', methods=['GET'])
def get_customer_details(bank_id, customer_id):
    """Get detailed information about a customer"""
    if bank_id not in bank_data:
        return jsonify({'error': 'Invalid bank ID'}), 400
    
    df = bank_data[bank_id]
    
    if customer_id >= len(df):
        return jsonify({'error': 'Invalid customer ID'}), 400
    
    customer_row = df.iloc[customer_id]
    
    customer_details = {
        'customer_id': customer_id,
        'bank': f'Bank {bank_id}',
        'features': {}
    }
    
    for feature in feature_names:
        customer_details['features'][feature] = float(customer_row[feature])
    
    customer_details['actual_default'] = int(customer_row['default'])
    
    return jsonify(customer_details)

def get_risk_level(prob):
    if prob < 0.33: return "Low Risk"
    if prob < 0.66: return "Medium Risk"
    return "High Risk"

def get_risk_color(prob):
    if prob < 0.33: return "#27ae60" # Green
    if prob < 0.66: return "#f39c12" # Orange
    return "#e74c3c" # Red

@app.route('/api/predict', methods=['POST'])
def predict_all_banks():
    """Make predictions across all banks for a given customer"""
    
    data = request.json
    
    if 'features' not in data:
        return jsonify({'error': 'Missing features in request'}), 400
    
    features = data['features']
    
    # Validate feature count
    if len(features) != len(feature_names):
        return jsonify({'error': f'Expected {len(feature_names)} features, got {len(features)}'}), 400
    
    # Get feature values in correct order
    feature_values_np = np.array([features.get(fname, 0.0) for fname in feature_names]).reshape(1, -1)
    
    predictions = []
    
    # Local Predictions
    for bank in BANKS:
        # Scale features
        scaled_features_np = bank_scalers[bank].transform(feature_values_np)
        
        if MODEL_MODE == 'pytorch_fl_kan':
            scaled_features_torch = torch.FloatTensor(scaled_features_np)
            with torch.no_grad():
                risk_probability = float(bank_models_mlp[bank](scaled_features_torch).item())
            prediction = 1 if risk_probability > 0.5 else 0
            confidence = round(abs(risk_probability - 0.5) * 200, 2)
        else:
            # Get prediction
            model = bank_models_mlp[bank]
            risk_probability = float(model.predict_proba(scaled_features_np)[0, 1])
            prediction = int(model.predict(scaled_features_np)[0])
            confidence = round(max(model.predict_proba(scaled_features_np)[0]) * 100, 2)
        
        # Determine risk level
        risk_level = get_risk_level(risk_probability)
        risk_color = get_risk_color(risk_probability)
        
        # Determine eligibility
        eligible = "Eligible" if prediction == 0 else "Not Eligible"
        
        predictions.append({
            'bank': f'Bank {bank}',
            'is_global': False,
            'prediction': int(prediction),
            'risk_probability': round(risk_probability, 4),
            'risk_level': risk_level,
            'risk_color': risk_color,
            'eligible': eligible,
            'confidence': confidence
        })
    
    # Global Predictions
    if MODEL_MODE == 'pytorch_fl_kan':
        # Use Bank A's scaler as a reference for global models
        scaled_global_torch = torch.FloatTensor(bank_scalers['A'].transform(feature_values_np))
        
        # Global MLP
        with torch.no_grad():
            prob_g_mlp = float(global_models['MLP'](scaled_global_torch).item())
        predictions.append({
            'bank': 'GLOBAL (FedAvg MLP)',
            'is_global': True,
            'prediction': 1 if prob_g_mlp > 0.5 else 0,
            'risk_probability': round(prob_g_mlp, 4),
            'risk_level': get_risk_level(prob_g_mlp),
            'risk_color': get_risk_color(prob_g_mlp),
            'eligible': "Eligible" if prob_g_mlp <= 0.5 else "Not Eligible",
            'confidence': round(abs(prob_g_mlp - 0.5) * 200, 2)
        })
        
        # Global KAN
        if KAN:
            with torch.no_grad():
                prob_g_kan = float(global_models['KAN'](scaled_global_torch).item())
            predictions.append({
                'bank': 'GLOBAL (FedAvg KAN)',
                'is_global': True,
                'prediction': 1 if prob_g_kan > 0.5 else 0,
                'risk_probability': round(prob_g_kan, 4),
                'risk_level': get_risk_level(prob_g_kan),
                'risk_color': get_risk_color(prob_g_kan),
                'eligible': "Eligible" if prob_g_kan <= 0.5 else "Not Eligible",
                'confidence': round(abs(prob_g_kan - 0.5) * 200, 2)
            })
    
    return jsonify({
        'predictions': predictions,
        'feature_values': {feature_names[i]: float(feature_values_np[0, i]) for i in range(len(feature_names))}
    })

@app.route('/api/bank-metrics', methods=['GET'])
def get_bank_metrics():
    """Get performance metrics for all banks"""
    
    all_metrics = []
    
    for bank in BANKS:
        with open(f'Bank{bank}_metrics.json', 'r') as f:
            metrics = json.load(f)
            all_metrics.append(metrics)
    
    return jsonify({'metrics': all_metrics})

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'banks': BANKS})

if __name__ == '__main__':
    initialize()
    app.run(debug=False, host='0.0.0.0', port=5000)
