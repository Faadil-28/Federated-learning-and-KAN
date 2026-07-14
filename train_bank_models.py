import pandas as pd
import numpy as np
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, roc_auc_score, precision_score, recall_score, f1_score
import json
import pickle
import warnings
warnings.filterwarnings('ignore')

# Set random seeds for reproducibility
np.random.seed(42)

def train_bank_model(bank_name, data_file):
    """Train a model for a specific bank"""
    
    print(f"\n{'='*60}")
    print(f"Training {bank_name} Model")
    print(f"{'='*60}")
    
    # Load data
    df = pd.read_csv(data_file)
    print(f"Loaded {len(df)} records from {data_file}")
    
    # Separate features and target
    X = df.iloc[:, :-1].values
    y = df.iloc[:, -1].values
    
    print(f"Features shape: {X.shape}")
    print(f"Target distribution - Default: {sum(y)} ({100*sum(y)/len(y):.1f}%), Non-default: {len(y)-sum(y)}")
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train MLP model
    model = MLPClassifier(
        hidden_layer_sizes=(64, 32, 16),
        max_iter=500,
        learning_rate_init=0.001,
        random_state=42,
        early_stopping=True,
        validation_fraction=0.1,
        n_iter_no_change=20,
        verbose=0
    )
    
    print("Training model...")
    model.fit(X_train_scaled, y_train)
    
    # Predictions
    y_pred_train = model.predict(X_train_scaled)
    y_pred_test = model.predict(X_test_scaled)
    y_pred_train_proba = model.predict_proba(X_train_scaled)[:, 1]
    y_pred_test_proba = model.predict_proba(X_test_scaled)[:, 1]
    
    # Calculate metrics
    train_acc = accuracy_score(y_train, y_pred_train)
    test_acc = accuracy_score(y_test, y_pred_test)
    train_auc = roc_auc_score(y_train, y_pred_train_proba)
    test_auc = roc_auc_score(y_test, y_pred_test_proba)
    precision = precision_score(y_test, y_pred_test)
    recall = recall_score(y_test, y_pred_test)
    f1 = f1_score(y_test, y_pred_test)
    
    print(f"\n{bank_name} Model Performance:")
    print(f"  Train Accuracy: {train_acc:.4f}, Test Accuracy: {test_acc:.4f}")
    print(f"  Train AUC: {train_auc:.4f}, Test AUC: {test_auc:.4f}")
    print(f"  Precision: {precision:.4f}, Recall: {recall:.4f}, F1: {f1:.4f}")
    
    # Save model and scaler
    bank_short = bank_name.replace(" ", "")
    with open(f'{bank_short}_model.pkl', 'wb') as f:
        pickle.dump(model, f)
    with open(f'{bank_short}_scaler.pkl', 'wb') as f:
        pickle.dump(scaler, f)
    
    # Save metrics
    metrics = {
        'bank': bank_name,
        'train_accuracy': float(train_acc),
        'test_accuracy': float(test_acc),
        'train_auc': float(train_auc),
        'test_auc': float(test_auc),
        'precision': float(precision),
        'recall': float(recall),
        'f1_score': float(f1)
    }
    
    with open(f'{bank_short}_metrics.json', 'w') as f:
        json.dump(metrics, f, indent=2)
    
    return model, scaler, metrics

# Train all bank models
banks = ['Bank A', 'Bank B', 'Bank C', 'Bank D', 'Bank E']
all_metrics = []

for i, bank in enumerate(banks):
    bank_file = f'Bank{bank.split()[-1]}_data.csv'
    model, scaler, metrics = train_bank_model(bank, bank_file)
    all_metrics.append(metrics)

# Save all metrics
with open('all_bank_metrics.json', 'w') as f:
    json.dump(all_metrics, f, indent=2)

print("\n" + "="*60)
print("All models trained and saved successfully!")
print("="*60)
