from pydantic import BaseModel, Field


class PowerPlantInput(BaseModel):
    AT: float = Field(..., description="Ambient Temperature")
    V: float = Field(..., description="Exhaust Vacuum")
    AP: float = Field(..., description="Ambient Pressure")
    RH: float = Field(..., description="Relative Humidity")


class PredictionResponse(BaseModel):
    predicted_power_output: float