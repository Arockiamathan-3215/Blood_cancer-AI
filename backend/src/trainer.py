from xgboost import XGBClassifier
from sklearn.model_selection import train_test_split
import joblib
import os

from src.config_loader import load_config

# Load config
config = load_config()

def train_model(X, y):
    """
    Train XGBoost model and save it to backend/models/
    """

    # 🔹 Config values
    test_size = config.training.test_size
    random_state = config.training.random_state
    params = config.xgboost

    # 🔹 Absolute model path
    backend_dir = os.path.dirname(os.path.dirname(__file__))  # backend/
    model_path = os.path.join(backend_dir, "models", "xgb_model.joblib")
    os.makedirs(os.path.dirname(model_path), exist_ok=True)  # ensure folder exists

    # 🔹 Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=test_size,
        random_state=random_state
    )

    # 🔹 Model
    model = XGBClassifier(
        n_estimators=params.n_estimators,
        learning_rate=params.learning_rate,
        max_depth=params.max_depth,
        subsample=params.subsample,
        colsample_bytree=params.colsample_bytree,
        objective='multi:softprob',
        num_class=len(set(y)),
        verbosity=1
    )

    # 🔹 Train
    model.fit(X_train, y_train)

    # 🔹 Save model
    joblib.dump(model, model_path)
    print(f"✅ Model saved at: {model_path}")

    # 🔹 Predictions
    y_pred = model.predict(X_test)

    return model, X_test, y_test, y_pred