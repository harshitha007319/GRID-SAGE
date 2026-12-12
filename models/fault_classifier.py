import numpy as np
import pandas as pd
import joblib
import matplotlib.pyplot as plt

from pathlib import Path
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score

# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data" / "processed"
MODEL_DIR = BASE_DIR / "models"

DATA_DIR.mkdir(parents=True, exist_ok=True)

print("GRID-SAGE AI MODEL TRAINING")
print("-" * 40)

# Generate synthetic training data
np.random.seed(42)

samples = 3000

voltage = np.random.uniform(0.80, 1.20, samples)
line_loading = np.random.uniform(0, 150, samples)

labels = []

for v, loading in zip(voltage, line_loading):

    if v < 0.95:
        labels.append("UNDER_VOLTAGE")

    elif v > 1.05:
        labels.append("OVER_VOLTAGE")

    elif loading > 100:
        labels.append("OVERLOAD")

    else:
        labels.append("NORMAL")

# Create dataset
df = pd.DataFrame({
    "voltage": voltage,
    "line_loading": line_loading,
    "fault": labels
})

df.to_csv(DATA_DIR / "training_dataset.csv", index=False)

X = df[["voltage", "line_loading"]]
y = df["fault"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Train AI model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Evaluate model
predictions = model.predict(X_test)

print("\nCLASSIFICATION REPORT:")
print(classification_report(y_test, predictions))

print("Accuracy:", accuracy_score(y_test, predictions))

# Save trained model
joblib.dump(model, MODEL_DIR / "grid_fault_model.pkl")

# Feature importance
importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

importance.to_csv(
    DATA_DIR / "feature_importance.csv",
    index=False
)

# Create feature importance graph
plt.figure(figsize=(8, 5))

plt.bar(
    importance["Feature"],
    importance["Importance"]
)

plt.title("GRID-SAGE AI Feature Importance")
plt.xlabel("Input Features")
plt.ylabel("Importance Score")
plt.tight_layout()

plt.savefig(
    DATA_DIR / "feature_importance.png",
    dpi=300
)

plt.close()

print("\nFEATURE IMPORTANCE:")
print(importance)

print("\nMODEL TRAINED SUCCESSFULLY!")
print("Model saved successfully.")
print("Feature importance report generated.")