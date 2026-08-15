"""
BankingMLP — PyTorch MLP architecture for credit default prediction.
"""
import torch
import torch.nn as nn


class BankingMLP(nn.Module):
    """3-layer MLP: 64 → 32 → 16 with ReLU, Dropout(0.3), Sigmoid output."""

    def __init__(self, input_size: int = 23):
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
            nn.Sigmoid(),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.layers(x)
