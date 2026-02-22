import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib


df = pd.read_csv("deduction_dataset.csv")

X = df[['income', 'age']]

y = df[['optimal_80c', 'optimal_80d', 'optimal_nps']]


model = RandomForestRegressor()

model.fit(X, y)

joblib.dump(model, "deduction_ai_model.pkl")

print("Deduction AI model trained")
