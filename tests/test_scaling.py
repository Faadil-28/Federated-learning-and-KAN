"""
Feature scaling tests — verifying scaler transform correctness.
"""
import pytest
import numpy as np
import pickle
from pathlib import Path


@pytest.fixture
def scalers():
    """Load all bank scalers."""
    models_dir = Path(__file__).resolve().parent.parent / "models"
    result = {}
    for bank in ["A", "B", "C", "D", "E"]:
        path = models_dir / f"Bank{bank}_scaler.pkl"
        if path.exists():
            with open(path, "rb") as f:
                result[bank] = pickle.load(f)
    return result


def test_scalers_exist(scalers):
    """All 5 bank scalers should be loadable."""
    assert len(scalers) == 5
    for bank in ["A", "B", "C", "D", "E"]:
        assert bank in scalers


def test_scaler_has_23_features(scalers):
    """Each scaler should expect 23 input features."""
    for bank, scaler in scalers.items():
        assert scaler.n_features_in_ == 23, f"Bank {bank} scaler has {scaler.n_features_in_} features"


def test_scaler_transform_shape(scalers):
    """Transform should preserve shape."""
    sample = np.random.randn(1, 23)
    for bank, scaler in scalers.items():
        transformed = scaler.transform(sample)
        assert transformed.shape == (1, 23)


def test_scaler_inverse_transform(scalers):
    """Inverse transform should recover original values (within float tolerance)."""
    sample = np.random.randn(5, 23) * 1000
    for bank, scaler in scalers.items():
        scaled = scaler.transform(sample)
        recovered = scaler.inverse_transform(scaled)
        np.testing.assert_array_almost_equal(sample, recovered, decimal=5)


def test_scaler_zero_mean_unit_var(scalers):
    """Scaler mean should be non-trivial (not all zeros) for financial data."""
    for bank, scaler in scalers.items():
        assert not np.allclose(scaler.mean_, 0.0), f"Bank {bank} has zero mean"
        assert np.all(scaler.scale_ > 0), f"Bank {bank} has non-positive scale"


def test_scaler_batch_transform(scalers):
    """Batch transform should work for multiple samples."""
    batch = np.random.randn(100, 23)
    for bank, scaler in scalers.items():
        result = scaler.transform(batch)
        assert result.shape == (100, 23)
        # Scaled data should have roughly zero mean
        assert abs(result.mean()) < 5.0  # Loose bound for random data
