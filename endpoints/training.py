import os
import sqlite3
import joblib
import pandas as pd
from datetime import datetime
from fastapi import APIRouter

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

router = APIRouter()

MODEL_PATH = "models/rf_model.pkl"

@router.post("/train-model")
def train_model():
    conn = sqlite3.connect("database/superstore.db")
    df = pd.read_sql_query("SELECT * FROM superstore_cleaned", conn)

    y_column = 'Segmentation'
    X_columns = ['Gender','Ever_Married','Age','Graduated','Profession',
                 'Work_Experience','Spending_Score','Family_Size','Var_1']

    X = df[X_columns]
    y = df[y_column]

    # 90/10 split
    X_train, X_new, y_train, y_new = train_test_split(
        X, y, test_size=0.10, random_state=42
    )

    # Best params
    best_params = {
        'bootstrap': True,
        'max_depth': 11,
        'max_features': 'sqrt',
        'min_samples_leaf': 1,
        'min_samples_split': 8,
        'n_estimators': 373
    }

    model = RandomForestClassifier(**best_params, random_state=42)
    model.fit(X_train, y_train)

    # Save model
    os.makedirs("models", exist_ok=True)
    joblib.dump(model, MODEL_PATH)

    # Predict train
    train_preds = model.predict(X_train)

    # Insert into predictions table
    cursor = conn.cursor()
    for pred in train_preds:
        cursor.execute(
            "INSERT INTO predictions (timestamp, predicted_class, source) VALUES (?, ?, ?)",
            (datetime.now().isoformat(), int(pred), "train")
        )

    conn.commit()
    conn.close()

    return {
        "status": "success",
        "message": "Model trained and predictions saved",
        "train_size": len(X_train),
        "new_input_size": len(X_new)
    }
