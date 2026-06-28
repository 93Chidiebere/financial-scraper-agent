import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier
from sklearn.preprocessing import LabelEncoder
import joblib

# Load data
df = pd.read_csv("data/transactions.csv")

# Encode categorical
le = LabelEncoder()
df["location_enc"] = le.fit_transform(df["location"])

X = df[["amount","location_enc"]]
y = df["is_fraud"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = XGBClassifier(use_label_encoder=False, eval_metric="logloss")
model.fit(X_train, y_train)

# Save model and label encoder
joblib.dump(model, "models/fraud_model.pkl")
joblib.dump(le, "models/location_encoder.pkl")

print("Fraud detection model trained and saved!")