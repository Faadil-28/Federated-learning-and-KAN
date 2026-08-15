"""
Flower Federated Learning client.
Each bank runs an instance of this client, connecting to the Flower server via LAN.
"""
import argparse
import pickle
from collections import OrderedDict
from pathlib import Path

import flwr as fl
import numpy as np
import pandas as pd
import torch
import torch.nn as nn
import torch.optim as optim
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from torch.utils.data import DataLoader, TensorDataset

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from ml.mlp import BankingMLP

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
MODELS_DIR = Path(__file__).resolve().parent.parent / "models"


class BankClient(fl.client.NumPyClient):
    """Flower NumPy client for a single bank node."""

    def __init__(self, bank_id: str, epochs: int = 2, batch_size: int = 32):
        self.bank_id = bank_id
        self.epochs = epochs
        self.batch_size = batch_size

        # Load data
        df = pd.read_csv(DATA_DIR / f"Bank{bank_id}_data.csv")
        X = df.iloc[:, :-1].values
        y = df.iloc[:, -1].values.reshape(-1, 1)

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )

        self.scaler = StandardScaler()
        X_train = self.scaler.fit_transform(X_train)
        X_test = self.scaler.transform(X_test)

        # Save scaler
        with open(MODELS_DIR / f"Bank{bank_id}_scaler.pkl", "wb") as f:
            pickle.dump(self.scaler, f)

        self.train_loader = DataLoader(
            TensorDataset(torch.FloatTensor(X_train), torch.FloatTensor(y_train)),
            batch_size=batch_size, shuffle=True,
        )
        self.X_test = torch.FloatTensor(X_test)
        self.y_test = torch.FloatTensor(y_test)

        # Initialize model
        self.model = BankingMLP(input_size=X_train.shape[1])
        self.criterion = nn.BCELoss()

        print(f"[Bank {bank_id}] Loaded {len(df)} records, "
              f"train={len(X_train)}, test={len(X_test)}")

    def get_parameters(self, config):
        """Return model parameters as a list of NumPy ndarrays."""
        return [val.cpu().numpy() for _, val in self.model.state_dict().items()]

    def set_parameters(self, parameters):
        """Set model parameters from a list of NumPy ndarrays."""
        params_dict = zip(self.model.state_dict().keys(), parameters)
        state_dict = OrderedDict(
            {k: torch.tensor(v) for k, v in params_dict}
        )
        self.model.load_state_dict(state_dict, strict=True)

    def fit(self, parameters, config):
        """Train the model on local data."""
        self.set_parameters(parameters)
        self.model.train()
        optimizer = optim.Adam(self.model.parameters(), lr=0.001)

        for epoch in range(self.epochs):
            total_loss = 0.0
            for batch_x, batch_y in self.train_loader:
                optimizer.zero_grad()
                outputs = self.model(batch_x)
                loss = self.criterion(outputs, batch_y)
                loss.backward()
                optimizer.step()
                total_loss += loss.item()

        # Save local model
        torch.save(self.model.state_dict(), MODELS_DIR / f"Bank{self.bank_id}_mlp_local.pt")
        print(f"[Bank {self.bank_id}] Training complete, loss: {total_loss:.4f}")

        return self.get_parameters(config={}), len(self.train_loader.dataset), {}

    def evaluate(self, parameters, config):
        """Evaluate the model on local test data."""
        self.set_parameters(parameters)
        self.model.eval()

        with torch.no_grad():
            outputs = self.model(self.X_test)
            loss = self.criterion(outputs, self.y_test).item()
            preds = (outputs > 0.5).float()
            accuracy = (preds == self.y_test).float().mean().item()

        print(f"[Bank {self.bank_id}] Eval — loss: {loss:.4f}, accuracy: {accuracy:.4f}")
        return float(loss), len(self.X_test), {"accuracy": float(accuracy)}


def main():
    parser = argparse.ArgumentParser(description="Flower Bank Client")
    parser.add_argument("--bank", type=str, required=True, help="Bank ID (A, B, C, D, E)")
    parser.add_argument("--server", type=str, default="127.0.0.1:8080", help="Flower server address")
    parser.add_argument("--epochs", type=int, default=2, help="Local training epochs per round")
    args = parser.parse_args()

    client = BankClient(bank_id=args.bank, epochs=args.epochs)
    fl.client.start_numpy_client(server_address=args.server, client=client)


if __name__ == "__main__":
    main()
