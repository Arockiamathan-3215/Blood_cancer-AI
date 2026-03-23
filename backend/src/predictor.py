# backend/src/predictor.py

import os
import cv2
import numpy as np
import joblib

from .feature_engine import load_models, extract_single
from .config_loader import load_config

# 🔹 Load config
config = load_config()

IMG_SIZE = config.data.img_size
CLASSES = config.data.classes

# 🔹 Absolute path for XGBoost model
MODEL_PATH = os.path.join(os.path.dirname(__file__), "../models/xgb_model.joblib")
MODEL_PATH = os.path.abspath(MODEL_PATH)

# 🔹 Load CNN models once
models_dir = os.path.join(os.path.dirname(__file__), "../models/cnn_extractors")
models_dir = os.path.abspath(models_dir)
models = load_models(models_dir)  # ensure load_models uses this path

# 🔹 Load XGBoost model safely
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(
        f"XGBoost model not found at {MODEL_PATH}. "
        "Run train_pipeline.py first to generate the model."
    )

xgb_model = joblib.load(MODEL_PATH)
print(f"✅ XGBoost model loaded from: {MODEL_PATH}")


# 🔹 Image preprocessing
def preprocess(path):
    """
    Read and preprocess image: resize, normalize, 3-channel conversion
    """
    img = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise ValueError(f"Invalid image path: {path}")

    img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))

    # Convert grayscale → 3 channels
    img = np.expand_dims(img, axis=-1)
    img = np.repeat(img, 3, axis=-1)

    # Normalize to [0,1]
    img = img / 255.0

    # Add batch dimension
    return np.expand_dims(img, axis=0)


# 🔹 Prediction function
def predict(path):
    """
    Predict class of a single image
    Returns prediction, confidence, and probabilities
    """
    try:
        # Preprocess
        img = preprocess(path)

        # Extract features using CNN models
        features = extract_single(models, img)

        # Predict class
        pred = xgb_model.predict(features)[0]
        probs = xgb_model.predict_proba(features)[0]

        return {
            "prediction": CLASSES[int(pred)],
            "confidence": float(np.max(probs)),
            "probabilities": {CLASSES[i]: float(probs[i]) for i in range(len(CLASSES))}
        }

    except Exception as e:
        return {"error": str(e)}