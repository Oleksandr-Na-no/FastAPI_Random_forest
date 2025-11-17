import sqlite3
import joblib
from datetime import datetime
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import pandas as pd

router = APIRouter()

MODEL_PATH = "models/rf_model.pkl"

class Person(BaseModel):
    Gender: int
    Ever_Married: int
    Age: float
    Graduated: int
    Profession: float
    Work_Experience: float
    Spending_Score: float
    Family_Size: float
    Var_1: float

@router.post("/predict")
def predict(person: Person):
    # Load model
    try:
        model = joblib.load(MODEL_PATH)
    except:
        raise HTTPException(status_code=500, detail="Model not trained.")

    conn = sqlite3.connect("database/superstore.db")
    cursor = conn.cursor()

    # Convert input → DataFrame
    df = pd.DataFrame([person.dict()])

    # Predict
    pred = int(model.predict(df)[0])

    # Save inference input
    cursor.execute("""
        INSERT INTO inference_inputs 
        (Gender, Ever_Married, Age, Graduated, Profession, Work_Experience,
         Spending_Score, Family_Size, Var_1)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, tuple(df.iloc[0].values))

    # Save prediction
    cursor.execute("""
        INSERT INTO predictions (timestamp, predicted_class, source)
        VALUES (?, ?, ?)
    """, (datetime.now().isoformat(), pred, "inference"))

    conn.commit()
    conn.close()

    return {"prediction": pred}

