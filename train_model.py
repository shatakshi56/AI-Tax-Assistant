import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

df = pd.read_csv("tax_dataset.csv")

X = df[[

    "income",
    "age",
    "section_80c",
    "section_80d",
    "section_80ccd",
    "section_24",
    "hra"

]]

y = df["regime"]

model = RandomForestClassifier(n_estimators=300)

model.fit(X, y)

joblib.dump(model, "tax_ai_model.pkl")

print("Model trained successfully")
