from fastapi import FastAPI 
from pydantic import BaseModel
import joblib
import pandas as pd
from typing import Literal

app = FastAPI(title="Student Exam Score Predictor API",
    description="Predicts math, reading, and writing scores using a serialized Scikit-learn pipeline.",
    version="1.0.0",)
model = joblib.load('student_model.joblib')

class StudentInput(BaseModel):
    gender: Literal["female", "male"]
    race_ethnicity: Literal["group A", "group B", "group C", "group D", "group E"]
    parental_level_of_education: Literal[
        "some high school",
        "high school",
        "some college",
        "associate's degree",
        "bachelor's degree",
        "master's degree",
    ]
    lunch: Literal["standard", "free/reduced"]
    test_preparation_course: Literal["none", "completed"]

class StudentPredictionResponse(BaseModel):
    math_score: float
    reading_score: float
    writing_score: float

@app.get('/')
def home():
    return {"message : Student Performance Indicator API is running"}

@app.get("/health")
def health_check():
    return {"status": "ok", "model_loaded": model is not None}



@app.post('/predict', response_model=StudentPredictionResponse)
def student_predict(data : StudentInput):
    input_df = pd.DataFrame([{
        "gender" : data.gender,
        "race/ethnicity" : data.race_ethnicity,
        "parental level of education" : data.parental_level_of_education,
        "lunch" : data.lunch,
        "test preparation course" : data.test_preparation_course}])

    preds = model.predict(input_df)[0]

    return {
        "math_score": round(float(preds[0]), 2),
        "reading_score" : round(float(preds[0]),2),
        "writing_score" : round(float(preds[0]),2),
    }

    







