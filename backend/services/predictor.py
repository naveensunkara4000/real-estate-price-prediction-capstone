import pickle
import pandas as pd

MODEL_PATH = "models/production_model.pkl"

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

def predict_price(data: dict) -> float:
    df = pd.DataFrame([data])
    prediction = model.predict(df)[0]
    return round(float(prediction), 2)
