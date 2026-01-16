from fastapi import FastAPI
from pydantic import BaseModel
import joblib

app = FastAPI()

# Load trained model
model = joblib.load("app/model.joblib")

class PredictionInput(BaseModel):
    features: list

@app.get("/")
def root():
    return {"status": "ML API is running"}

@app.post("/predict")
def predict(data: PredictionInput):
    prediction = model.predict([data.features])
    return {"prediction": int(prediction[0])}