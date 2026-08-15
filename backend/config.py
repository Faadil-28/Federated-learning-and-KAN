"""
Centralized configuration for the Federated Banking System.
"""
import os
from pathlib import Path

# Project root
BASE_DIR = Path(__file__).resolve().parent.parent

# Data & model directories
DATA_DIR = BASE_DIR / "data"
MODELS_DIR = BASE_DIR / "models"
CONFIGS_DIR = BASE_DIR / "configs"
FRONTEND_DIR = BASE_DIR / "frontend"

# Database
DATABASE_URL = f"sqlite+aiosqlite:///{BASE_DIR / 'fedbank.db'}"

# JWT Auth
SECRET_KEY = os.getenv("FEDBANK_SECRET_KEY", "fedbank-super-secret-key-change-in-prod-2026")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 3  # 3 minutes

# Banks
BANKS = ["A", "B", "C", "D", "E"]

# Server
HOST = os.getenv("FEDBANK_HOST", "0.0.0.0")
PORT = int(os.getenv("FEDBANK_PORT", "8000"))
CORS_ORIGINS = ["*"]

# Flower FL
FLOWER_SERVER_ADDRESS = os.getenv("FLOWER_SERVER", "0.0.0.0:8080")
FL_NUM_ROUNDS = int(os.getenv("FL_ROUNDS", "3"))
FL_LOCAL_EPOCHS = int(os.getenv("FL_EPOCHS", "2"))
