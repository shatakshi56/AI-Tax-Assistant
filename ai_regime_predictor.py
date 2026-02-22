import joblib
import os
import pandas as pd


class AIRegimePredictor:

    def __init__(self):

        if os.path.exists("tax_ai_model.pkl"):

            self.model = joblib.load("tax_ai_model.pkl")

        else:

            self.model = None


    def predict(self, income, age, deductions):

        if self.model is None:

            return "new"

        input_df = pd.DataFrame([{

            "income": income,

            "age": age,

            "section_80c": deductions.get("section_80c", 0),

            "section_80d": deductions.get("section_80d", 0),

            "section_80ccd": deductions.get("section_80ccd", 0),

            "section_24": deductions.get("section_24", 0),

            "hra": deductions.get("hra", 0)

        }])

        prediction = self.model.predict(input_df)

        return prediction[0]
