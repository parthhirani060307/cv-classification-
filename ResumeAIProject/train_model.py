
from pathlib import Path

import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

BASE_DIR = Path(__file__).parent
DATASET_PATH = BASE_DIR / "resume_dataset.csv"
MODEL_PATH = BASE_DIR / "ai_detector.pkl"

if not DATASET_PATH.exists():
    raise FileNotFoundError(
        "Create resume_dataset.csv before training."
    )

data = pd.read_csv(DATASET_PATH)

if not {"text", "label"}.issubset(data.columns):
    raise ValueError(
        "Dataset needs columns named text and label."
    )

data = data.dropna(subset=["text", "label"]).copy()

data["text"] = data["text"].astype(str).str.strip()
data["label"] = (
    data["label"].astype(str).str.strip().str.lower()
)

data = data[
    data["text"].str.len().ge(50)
    & data["label"].isin(["human", "ai"])
]

# Remove exact duplicate texts to reduce leakage.
data = data.drop_duplicates(subset=["text"])

if data["label"].nunique() != 2:
    raise ValueError(
        "Dataset must include both human and ai labels."
    )

if data["label"].value_counts().min() < 5:
    raise ValueError(
        "Add more examples for each class before training."
    )

X = data["text"]
y = data["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

model = Pipeline([
    (
        "tfidf",
        TfidfVectorizer(
            lowercase=True,
            ngram_range=(1, 2),
            max_features=30000,
            sublinear_tf=True
        )
    ),
    (
        "classifier",
        LogisticRegression(
            max_iter=1000,
            class_weight="balanced"
        )
    )
])

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("\nModel Evaluation")
print("----------------")
print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))
print(
    "Test accuracy:",
    round(accuracy_score(y_test, predictions), 4)
)

print("\nClassification Report")
print(
    classification_report(
        y_test,
        predictions,
        zero_division=0
    )
)

print("\nConfusion Matrix")
print(confusion_matrix(
    y_test,
    predictions,
    labels=["human", "ai"]
))

joblib.dump(model, MODEL_PATH)

print("\nModel saved to:", MODEL_PATH)
