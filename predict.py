import pickle
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel

class Customer(BaseModel):
    lead_source: str
    number_of_courses_viewed: int
    annual_income: float

class PredictResponse(BaseModel):
    will_convert: bool
    conversion_probability: float

app = FastAPI(title="Subscription Prediction")

# Load the prediction pipeline
with open('pipeline_v1.bin', 'rb') as f_in:
    pipeline = pickle.load(f_in)

@app.post("/predict", response_model=PredictResponse)
def predict(customer: Customer):
    customer_df = [customer.dict()]
    
    prediction_proba = pipeline.predict_proba(customer_df)[0, 1]
    
    will_convert = prediction_proba >= 0.5
    
    return PredictResponse(
        will_convert=will_convert,
        conversion_probability=float(prediction_proba)
    )

@app.get("/")
def read_root():
    return {"message": "Welcome to the Subscription Prediction API"}
