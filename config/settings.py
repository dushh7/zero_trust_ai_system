# config/settings.py

import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# =========================
# DATABASE CONFIG
# =========================
DB_PATH = os.path.join(BASE_DIR, "database", "secure_messages.db")

# =========================
# ENCRYPTION CONFIG
# =========================
# In production this should come from environment variable
SECRET_KEY = b"zero_trust_secret_key_123456"

# =========================
# AI MODEL CONFIG
# =========================
MODEL_PATH = os.path.join(BASE_DIR, "ai_model", "classifier_model.pkl")

DATASET_PATH = os.path.join(BASE_DIR, "ai_model", "dataset.csv")

# =========================
# LOGGING
# =========================
LOG_FILE = os.path.join(BASE_DIR, "logs", "audit_logs.txt")