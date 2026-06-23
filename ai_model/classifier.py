# ai_model/classifier.py

import joblib
from config.settings import MODEL_PATH


class MessageClassifier:

    def __init__(self):

        # =========================
        # SAFE MODEL LOADING
        # =========================
        try:
            self.model, self.vectorizer = joblib.load(MODEL_PATH)

        except Exception as e:
            # fallback safe mode
            self.model = None
            self.vectorizer = None
            print(f"[WARNING] Model load failed: {e}")

    # =========================
    # PREDICTION ENGINE
    # =========================
    def predict(self, message: str):

        # =========================
        # INPUT SAFETY
        # =========================
        if not message or message.strip() == "":
            return {
                "label": "Normal",
                "risk_score": 0
            }

        message = message.strip()

        # =========================
        # MODEL CHECK SAFETY
        # =========================
        if self.model is None or self.vectorizer is None:
            return {
                "label": "Normal",
                "risk_score": 0
            }

        try:
            # =========================
            # VECTOR TRANSFORM
            # =========================
            vector = self.vectorizer.transform([message])
            prediction = self.model.predict(vector)[0]

            # =========================
            # SMART RISK SCORING
            # =========================
            risk_map = {
                "Normal": 10,
                "Sensitive": 60,
                "Critical": 95
            }

            score = risk_map.get(prediction, 20)

            return {
                "label": prediction,
                "risk_score": score
            }

        except Exception as e:
            return {
                "label": "Normal",
                "risk_score": 0,
                "error": str(e)
            }