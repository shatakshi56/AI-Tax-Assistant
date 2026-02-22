import joblib
import os
import pandas as pd


class AIDeductionPredictor:

    def __init__(self):

        model_path = "deduction_ai_model.pkl"

        if os.path.exists(model_path):

            self.model = joblib.load(model_path)

            # define feature names used during training
            self.feature_names = ["income", "age"]

        else:

            self.model = None

            self.feature_names = None


    def predict(self, income, age=30):

        if not self.model:

            return None


        try:

            # FIX: use DataFrame with feature names
            input_df = pd.DataFrame(
                [[income, age]],
                columns=self.feature_names
            )


            prediction = self.model.predict(input_df)[0]


            return {

                "section_80c": int(max(0, prediction[0])),

                "section_80d": int(max(0, prediction[1])),

                "section_80ccd": int(max(0, prediction[2]))

            }


        except Exception as e:

            print("AI Prediction Error:", e)

            return {

                "section_80c": 0,

                "section_80d": 0,

                "section_80ccd": 0

            }
