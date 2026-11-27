import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, roc_auc_score
import json
import pickle
import os
import copy
from kan import KAN

# Set seeds for reproducibility
torch.manual_seed(42)
np.random.seed(42)

# 1. Define MLP Architecture (PyTorch version of the original)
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

# 2. FedAvg Aggregation Function
def federated_averaging(global_model, local_models):
    """Performs Federated Averaging on a list of local models"""
    global_dict = global_model.state_dict()
    for k in global_dict.keys():
        # Stack weights from all local models and calculate the mean
        global_dict[k] = torch.stack([local_models[i].state_dict()[k].float() for i in range(len(local_models))], 0).mean(0)
    global_model.load_state_dict(global_dict)
    return global_model

# 3. Local Training Function for MLP
def train_mlp_local(model, train_loader, epochs=5, lr=0.001):
    model.train()
    optimizer = optim.Adam(model.parameters(), lr=lr)
    criterion = nn.BCELoss()
    
    for epoch in range(epochs):
        for batch_x, batch_y in train_loader:
            optimizer.zero_grad()
            outputs = model(batch_x)
            loss = criterion(outputs, batch_y)
            loss.backward()
            optimizer.step()

# 4. KAN Training Logic
# Note: pykan's KAN handles its own training usually, but for FL we'll extract/load weights manually.
def train_kan_local(model, dataset, epochs=5):
    """
    Local training for KAN. 
    pykan KAN.fit() expects a dictionary with 'train_input', 'train_label', etc.
    """
    # KAN's fit method is the correct one for training
    model.fit(dataset, opt="LBFGS", steps=epochs, loss_fn=nn.MSELoss())

def main():
    banks = ['A', 'B', 'C', 'D', 'E']
    input_size = 23
    num_rounds = 3
    local_epochs = 2
    
    print("--- Initializing Federated Learning with MLP and KAN ---")
    
    # Initialize Global Models
    global_mlp = BankingMLP(input_size)
    # KAN(width=[23, 1, 1]) is a very small KAN for demo. 
    # Let's use [23, 5, 1] for better capacity.
    global_kan = KAN(width=[input_size, 5, 1], grid=5, k=3, seed=42)
    
    # Load and Prepare Data
    bank_data = {}
    scalers = {}
    
    for bank in banks:
        df = pd.read_csv(f'Bank{bank}_data.csv')
        X = df.iloc[:, :-1].values
        y = df.iloc[:, -1].values.reshape(-1, 1)
        
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
        
        scaler = StandardScaler()
        X_train = scaler.fit_transform(X_train)
        X_test = scaler.transform(X_test)
        
        scalers[bank] = scaler
        
        # PyTorch Tensors
        train_dataset = TensorDataset(torch.FloatTensor(X_train), torch.FloatTensor(y_train))
        test_dataset = TensorDataset(torch.FloatTensor(X_test), torch.FloatTensor(y_test))
        
        # For KAN specifically
        kan_dataset = {
            'train_input': torch.FloatTensor(X_train),
            'train_label': torch.FloatTensor(y_train),
            'test_input': torch.FloatTensor(X_test),
            'test_label': torch.FloatTensor(y_test)
        }
        
        bank_data[bank] = {
            'train_loader': DataLoader(train_dataset, batch_size=32, shuffle=True),
            'kan_dataset': kan_dataset,
            'X_test': torch.FloatTensor(X_test),
            'y_test': torch.FloatTensor(y_test)
        }
        
        # Save Scaler
        with open(f'Bank{bank}_scaler.pkl', 'wb') as f:
            pickle.dump(scaler, f)

    # Federated Learning Rounds
    for r in range(num_rounds):
        print(f"\nCommunication Round {r+1}/{num_rounds}")
        
        local_mlp_models = []
        local_kan_models = []
        
        for bank in banks:
            print(f"  Training at Bank {bank}...")
            
            # --- MLP Local Training ---
            local_mlp = copy.deepcopy(global_mlp)
            train_mlp_local(local_mlp, bank_data[bank]['train_loader'], epochs=local_epochs)
            local_mlp_models.append(local_mlp)
            
            # --- KAN Local Training ---
            local_kan = copy.deepcopy(global_kan)
            train_kan_local(local_kan, bank_data[bank]['kan_dataset'], epochs=local_epochs)
            local_kan_models.append(local_kan)
            
            # If it's the last round, save local models as well
            if r == num_rounds - 1:
                torch.save(local_mlp.state_dict(), f'Bank{bank}_mlp_local.pt')
                # KAN objects can be pickled or state_dict saved
                torch.save(local_kan.state_dict(), f'Bank{bank}_kan_local.pt')
        
        # --- Federated Aggregation (FedAvg) ---
        print("  Aggregating weights...")
        global_mlp = federated_averaging(global_mlp, local_mlp_models)
        global_kan = federated_averaging(global_kan, local_kan_models)

    # Save Global Models
    print("\n--- Saving Global Models ---")
    torch.save(global_mlp.state_dict(), 'global_fedavg_mlp.pt')
    torch.save(global_kan.state_dict(), 'global_fedavg_kan.pt')
    
    # Save a flag file to let app.py know we are using PyTorch models
    with open('model_config.json', 'w') as f:
        json.dump({'mode': 'pytorch_fl_kan'}, f)

    print("Success! Federated Models (MLP & KAN) are ready.")

if __name__ == "__main__":
    try:
        main()
    except ImportError as e:
        print(f"Error: Missing dependencies. Please install: {e}")
        print("Run: pip install torch pykan")
