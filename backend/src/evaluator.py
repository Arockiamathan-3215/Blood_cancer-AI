from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)


def evaluate(y_true, y_pred, class_names=None):
    """
    Evaluate model predictions with multiple metrics
    """

    results = {
        "accuracy": accuracy_score(y_true, y_pred),
        "precision": precision_score(y_true, y_pred, average='macro', zero_division=0),
        "recall": recall_score(y_true, y_pred, average='macro', zero_division=0),
        "f1_score": f1_score(y_true, y_pred, average='macro', zero_division=0),
    }

    # Optional detailed report
    report = classification_report(
        y_true,
        y_pred,
        target_names=class_names if class_names else None,
        zero_division=0
    )

    # Confusion matrix
    cm = confusion_matrix(y_true, y_pred)

    return {
        "metrics": results,
        "classification_report": report,
        "confusion_matrix": cm.tolist()  # JSON-friendly
    }