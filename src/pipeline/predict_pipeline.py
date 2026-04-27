import os
import sys
import pandas as pd
from src.utils import load_object

class PredictPipeline:
    def __init__(self):
        self.model_path = os.path.join("artifacts", "model.pkl")
        self.preprocessor_path = os.path.join("artifacts", "preprocessor.pkl")

    def predict(self, features):
        try:
            model = load_object(file_path=self.model_path)
            preprocessor = load_object(file_path=self.preprocessor_path)
            data_scaled = preprocessor.transform(features)
            preds = model.predict(data_scaled)
            return preds
        except Exception as e:
            raise e

class CustomData:
    def __init__(self,
                 ph: float,
                 Hardness: float,
                 Solids: float,
                 Chloramines: float,
                 Sulfate: float,
                 Conductivity: float,
                 Organic_carbon: float,
                 Trihalomethanes: float,
                 Turbidity: float):

        self.ph = ph
        self.Hardness = Hardness
        self.Solids = Solids
        self.Chloramines = Chloramines
        self.Sulfate = Sulfate
        self.Conductivity = Conductivity
        self.Organic_carbon = Organic_carbon
        self.Trihalomethanes = Trihalomethanes
        self.Turbidity = Turbidity

    def get_data_as_data_frame(self):
        try:
            custom_data_input_dict = {
                "ph": [self.ph],
                "Hardness": [self.Hardness],
                "Solids": [self.Solids],
                "Chloramines": [self.Chloramines],
                "Sulfate": [self.Sulfate],
                "Conductivity": [self.Conductivity],
                "Organic_carbon": [self.Organic_carbon],
                "Trihalomethanes": [self.Trihalomethanes],
                "Turbidity": [self.Turbidity],
            }
            return pd.DataFrame(custom_data_input_dict)
        except Exception as e:
            raise e
