# ai_model/train_model.py

import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.settings import MODEL_PATH, DATASET_PATH

# =========================
# LOAD DATASET
# =========================
df = pd.read_csv(DATASET_PATH)

X = df["message"]
y = df["label"]

# =========================
# TEXT VECTORIZATION
# =========================
vectorizer = TfidfVectorizer()
X_vectorized = vectorizer.fit_transform(X)

# =========================
# TRAIN MODEL
# =========================
model = LogisticRegression()
model.fit(X_vectorized, y)

# =========================
# SAVE MODEL + VECTORIZER
# =========================
joblib.dump((model, vectorizer), MODEL_PATH)

print("✅ Model trained and saved successfully!")