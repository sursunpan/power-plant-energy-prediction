from pathlib import Path

import joblib
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "power_plant_xgb.joblib"


class PowerPlantPredictor:
    def __init__(self, model_path: Path):
        self.model = joblib.load(model_path)

    def predict(
        self,
        AT: float,
        V: float,
        AP: float,
        RH: float,
    ) -> float:
        input_data = pd.DataFrame(
            [[AT, V, AP, RH]],
            columns=["AT", "V", "AP", "RH"],
        )

        prediction = self.model.predict(input_data)[0]

        return float(prediction)


predictor = PowerPlantPredictor(MODEL_PATH)