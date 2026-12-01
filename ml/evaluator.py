# Multiclass evaluation utilities for model and baseline comparison.
from __future__ import annotations

from sklearn.metrics import (accuracy_score, classification_report,
                             confusion_matrix, precision_score, recall_score,
                             f1_score)

from ml.labels import LABEL_NAMES


# Menghitung accuracy, precision, recall, F1 (macro dan weighted), dan confusion matrix untuk 3 kelas
def evaluate_predictions(y_true, y_pred):
    labels = [0, 1, 2]
    return {
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "precision_macro": float(precision_score(y_true, y_pred, labels=labels,
                                                   average="macro", zero_division=0)),
        "recall_macro": float(recall_score(y_true, y_pred, labels=labels,
                                           average="macro", zero_division=0)),
        "f1_macro": float(f1_score(y_true, y_pred, labels=labels,
                                   average="macro", zero_division=0)),
        "precision_weighted": float(precision_score(y_true, y_pred, labels=labels,
                                                       average="weighted", zero_division=0)),
        "recall_weighted": float(recall_score(y_true, y_pred, labels=labels,
                                               average="weighted", zero_division=0)),
        "f1_weighted": float(f1_score(y_true, y_pred, labels=labels,
                                      average="weighted", zero_division=0)),
        "confusion_matrix": confusion_matrix(y_true, y_pred, labels=labels).tolist(),
        "classification_report": classification_report(
            y_true, y_pred, labels=labels,
            target_names=[LABEL_NAMES[x] for x in labels],
            output_dict=True, zero_division=0,
        ),
        "class_labels": labels,
    }
