from src.data_loader import load_data
from src.feature_engine import load_models, extract_features
from src.trainer import train_model
from src.evaluator import evaluate
from src.config_loader import load_config

import numpy as np
import os

# 🔹 Load config
config = load_config()

DATA_PATH = config.data.path
CLASSES = config.data.classes
SAVE_DIR = config.paths.saved_features

os.makedirs(SAVE_DIR, exist_ok=True)

# 1️⃣ Load Data
print("📥 Loading data...")
X, y = load_data(DATA_PATH, CLASSES)

print(f"Dataset loaded: {X.shape}")

# 2️⃣ Load CNN Models
print("🧠 Loading CNN models...")
models = load_models()

# 3️⃣ Feature Extraction
print("⚡ Extracting features...")
X_features = extract_features(models, X)

print(f"Features shape: {X_features.shape}")

# 4️⃣ Save features (optional but powerful)
np.save(os.path.join(SAVE_DIR, "X_features.npy"), X_features)
np.save(os.path.join(SAVE_DIR, "y.npy"), y)

# 5️⃣ Train Model
print("🚀 Training XGBoost...")
model, X_test, y_test, y_pred = train_model(X_features, y)

# 6️⃣ Evaluate
print("📊 Evaluating model...")
results = evaluate(y_test, y_pred, class_names=CLASSES)

print("\n✅ Final Metrics:")
print(results["metrics"])

print("\n📄 Classification Report:")
print(results["classification_report"])