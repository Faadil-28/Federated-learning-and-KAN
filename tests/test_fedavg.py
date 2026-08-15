"""
FedAvg aggregation correctness tests.
"""
import pytest
import torch
import numpy as np
import copy

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from ml.mlp import BankingMLP


def federated_averaging(global_model, local_models):
    """Replicate FedAvg logic for testing."""
    global_dict = global_model.state_dict()
    for k in global_dict.keys():
        global_dict[k] = torch.stack(
            [m.state_dict()[k].float() for m in local_models], 0
        ).mean(0)
    global_model.load_state_dict(global_dict)
    return global_model


def test_fedavg_identical_models():
    """FedAvg of identical models should return the same model."""
    model = BankingMLP(23)
    copies = [copy.deepcopy(model) for _ in range(3)]
    global_model = BankingMLP(23)
    result = federated_averaging(global_model, copies)

    for k in model.state_dict():
        torch.testing.assert_close(
            result.state_dict()[k],
            model.state_dict()[k],
        )


def test_fedavg_two_models_averaging():
    """FedAvg of two models should produce parameter-wise mean."""
    m1 = BankingMLP(23)
    m2 = BankingMLP(23)

    # Manually set weights
    with torch.no_grad():
        for p1, p2 in zip(m1.parameters(), m2.parameters()):
            p1.fill_(2.0)
            p2.fill_(4.0)

    global_model = BankingMLP(23)
    result = federated_averaging(global_model, [m1, m2])

    for p in result.parameters():
        assert torch.allclose(p, torch.full_like(p, 3.0)), "FedAvg should produce mean=3.0"


def test_fedavg_preserves_architecture():
    """FedAvg result should have same architecture and be callable."""
    models = [BankingMLP(23) for _ in range(5)]
    global_model = BankingMLP(23)
    result = federated_averaging(global_model, models)

    # Should be callable with correct input
    x = torch.randn(1, 23)
    output = result(x)
    assert output.shape == (1, 1)
    assert 0 <= output.item() <= 1  # Sigmoid output


def test_fedavg_output_changes():
    """Averaged model should produce different output than any single model (usually)."""
    torch.manual_seed(42)
    models = [BankingMLP(23) for _ in range(5)]

    # Diversify models
    for i, m in enumerate(models):
        with torch.no_grad():
            for p in m.parameters():
                p.add_(torch.randn_like(p) * (i + 1))

    global_model = BankingMLP(23)
    result = federated_averaging(global_model, models)

    x = torch.randn(1, 23)
    outputs = [m(x).item() for m in models]
    avg_output = result(x).item()

    # Averaged output should differ from individual outputs
    assert not all(abs(avg_output - o) < 1e-6 for o in outputs)


def test_fedavg_number_of_parameters():
    """Check BankingMLP has expected parameter count."""
    model = BankingMLP(23)
    total_params = sum(p.numel() for p in model.parameters())
    # 23*64+64 + 64*32+32 + 32*16+16 + 16*1+1 = 1472+64+2048+32+512+16+16+1 = 3697
    assert total_params > 3000, f"Expected >3000 params, got {total_params}"
    assert total_params < 10000, f"Expected <10000 params, got {total_params}"
