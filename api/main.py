from fastapi import FastAPI

from api.predictor import predictor
from api.schemas import PowerPlantInput, PredictionResponse


app = FastAPI(
    title="Power Plant Energy Prediction API",
    description="Predict electrical power output using a trained XGBoost model.",
    version="1.0.0",
)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict", response_model=PredictionResponse)
def predict(data: PowerPlantInput):
    prediction = predictor.predict(
        AT=data.AT,
        V=data.V,
        AP=data.AP,
        RH=data.RH,
    )

    return PredictionResponse(
        predicted_power_output=prediction
    )