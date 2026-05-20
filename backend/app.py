from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib

from fastapi.middleware.cors import CORSMiddleware

# Load trained model
model = joblib.load("model.pkl")

app = FastAPI(title="Mobile price predicting")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Input schema
class MobilePrice(BaseModel):

    Company_Name: str

    Mobile_Weight: float

    RAM: float

    Front_Camera: float

    Back_Camera: float

    Processor: str

    Battery_Capacity: int

    Screen_Size: float

    Launched_Year: int


# Prediction endpoint
@app.post("/predict")
def predict(data: MobilePrice):

    df = pd.DataFrame([data.model_dump()])

    # Rename columns to match training dataset
    df.rename(columns={
        "Company_Name": "Company Name",
        "Mobile_Weight": "Mobile Weight",
        "Front_Camera": "Front Camera",
        "Back_Camera": "Back Camera",
        "Battery_Capacity": "Battery Capacity",
        "Screen_Size": "Screen Size",
        "Launched_Year": "Launched Year"
    }, inplace=True)

    prediction = model.predict(df)[0]

    return {
        "Mobile Price Prediction": round(float(prediction), 2)
    }