# 📄 Model Code Implementation Details

This document explicitly states the code, line numbers, and functions used for the **MLP** and **KAN** architectures in the Federated Banking System.

---

## 🧠 1. Multi-Layer Perceptron (MLP)

The MLP is a traditional deep learning architecture using fully connected layers with ReLU activations.

### Class Definition
**Location:** `app.py`, Lines 28–45
**Architecture:** `23 → 64 → 32 → 16 → 1`

```python
28: class BankingMLP(nn.Module):
29:     def __init__(self, input_size=23):
30:         super(BankingMLP, self).__init__()
31:         self.layers = nn.Sequential(
32:             nn.Linear(input_size, 64),
33:             nn.ReLU(),
34:             nn.Dropout(0.3),
35:             nn.Linear(64, 32),
36:             nn.ReLU(),
37:             nn.Dropout(0.3),
38:             nn.Linear(32, 16),
39:             nn.ReLU(),
40:             nn.Linear(16, 1),
41:             nn.Sigmoid()
42:         )
43:     
44:     def forward(self, x):
45:         return self.layers(x)
```

### Key Functions Used:
- `nn.Linear()`: Standard fully connected layer.
- `nn.ReLU()`: Non-linear activation function.
- `nn.Dropout(0.3)`: Regularization technique to prevent overfitting by randomly zeroing 30% of neurons during training.
- `nn.Sigmoid()`: Squashes output to `[0, 1]` for binary probability (Default vs No Default).

---

## 🌀 2. Kolmogorov-Arnold Network (KAN)

The KAN is a modern architecture where activation functions are learnable B-splines on the edges (connections) rather than fixed functions on the nodes.

### Initialization
**Location:** `federated_train.py`, Line 86
**Architecture:** `[23, 5, 1]` (Width)

```python
86: global_kan = KAN(width=[input_size, 5, 1], grid=5, k=3, seed=42)
```

### Parameters:
- `width=[23, 5, 1]`: 23 inputs, 5 hidden units, 1 output.
- `grid=5`: Number of intervals for the B-splines.
- `k=3`: Degree of the B-splines (cubic splines).

### Training Logic (Local)
**Location:** `federated_train.py`, Lines 49–60

```python
49: def train_kan_local(model, dataset, epochs=1):
50:     """Train KAN model locally using LBFGS"""
51:     # KAN's train method handles the internal LBFGS optimization
52:     model.train(dataset, opt="LBFGS", steps=epochs, lambda_l1=1.0, lambda_entropy=1.0)
53:     return model
```

### Key Functions Used:
- `KAN()`: The main constructor from the `pykan` library.
- `model.train()`: KAN's specialized training loop which implements the **Kolmogorov-Arnold Representation Theorem**.
- `opt="LBFGS"`: A second-order optimization algorithm (Limited-memory Broyden–Fletcher–Goldfarb–Shanno) which is more effective for the B-spline learning in KAN than standard SGD.

---

## 🌐 3. Federated Averaging (FedAvg)

This is the algorithm used to combine the MLP and KAN models from all 5 banks into a single Global Model.

### Aggregation Function
**Location:** `federated_train.py`, Lines 16–25

```python
16: def federated_averaging(global_model, local_models):
17:     """Standard FedAvg algorithm for weight aggregation"""
18:     global_dict = global_model.state_dict()
19:     for key in global_dict.keys():
20:         global_dict[key] = torch.stack(
21:             [local.state_dict()[key].float() for local in local_models]
22:         ).mean(dim=0)
23:     
24:     global_model.load_state_dict(global_dict)
25:     return global_model
```

### Function Logic:
- `state_dict()`: Retrieves the dictionary of weights/parameters.
- `torch.stack().mean(dim=0)`: Takes the mathematical average of all local weights across the 5 banks.
- `load_state_dict()`: Updates the global model with the newly calculated average weights.

---

### Summary of Differences:

| Feature | MLP Code Implementation | KAN Code Implementation |
|---------|-------------------------|-------------------------|
| **Core Layer** | `nn.Linear` (Fixed Weights) | `B-spline` (Learnable Edges) |
| **Activation** | `nn.ReLU` (Fixed) | `Spline Coefficients` (Learned) |
| **Optimizer** | `Adam` | `LBFGS` |
| **Pytorch Base** | Inherits `nn.Module` | Custom `KAN` Class |
| **Output** | `Sigmoid` for probability | Internal mapping |
