
from pathlib import Path

import joblib

from fastapi import FastAPI
from pydantic import BaseModel, Field


# Locate trained model
BASE_DIR = Path(__file__).resolve().parents[2]

MODEL_PATH = BASE_DIR / "ml" / "serving" / "iris_model.joblib"

if not MODEL_PATH.exists():
    raise RuntimeError("Trained model not found. Run train.py first.")

# Load model
saved_data = joblib.load(MODEL_PATH)

model = saved_data["model"]
target_names = saved_data["target_names"]

# Create API
app = FastAPI(
    title="Iris ML Prediction API",
    description="Machine Learning Model Serving",
    version="1.0.0"
)


# Input schema
class IrisInput(BaseModel):
    sepal_length: float = Field(gt=0)
    sepal_width: float = Field(gt=0)
    petal_length: float = Field(gt=0)
    petal_width: float = Field(gt=0)


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Iris ML API is running",
        "model": "Random Forest"
    }


# Health endpoint
@app.get("/health")
def health():
    return {
        "status": "healthy",
        "model_loaded": True
    }


# Prediction endpoint
@app.post("/predict")
def predict(data: IrisInput):

    features = [[
        data.sepal_length,
        data.sepal_width,
        data.petal_length,
        data.petal_width
    ]]

    prediction = int(model.predict(features)[0])

    probabilities = model.predict_proba(features)[0]

    return {
        "predicted_class": target_names[prediction],
        "confidence": round(
            float(probabilities[prediction]), 4
        )
    }

