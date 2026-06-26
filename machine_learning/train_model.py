import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score

# ==========================================
# LOAD DATASET
# ==========================================

df = pd.read_csv("data.csv", sep=";")


# ==========================================
# FEATURES
# ==========================================

features = [
    "Age at enrollment",
    "Admission grade",
    "Debtor",
    "Tuition fees up to date",
    "Scholarship holder",
    "Curricular units 1st sem (approved)",
    "Curricular units 1st sem (grade)",
    "Curricular units 2nd sem (approved)",
    "Curricular units 2nd sem (grade)",
    "Curricular units 2nd sem (evaluations)",
]

X = df[features]

y = df["Target"]


# ==========================================
# TRAIN TEST SPLIT
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)


# ==========================================
# MODEL
# ==========================================

model = RandomForestClassifier(n_estimators=200, max_depth=10, random_state=42)

model.fit(X_train, y_train)


# ==========================================
# EVALUATION
# ==========================================

y_pred = model.predict(X_test)

print("\nAccuracy:")
print(accuracy_score(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))


# ==========================================
# SAVE MODEL
# ==========================================

joblib.dump(model, "risk_model.pkl")

print("\nModel saved as risk_model.pkl")