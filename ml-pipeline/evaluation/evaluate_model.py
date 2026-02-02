import pandas as pd
import pickle
from sklearn.metrics import mean_absolute_error, r2_score

def evaluate():
    df = pd.read_csv("ml-pipeline/data/house_prices.csv")

    X = df.drop("price", axis=1)
    y = df["price"]

    with open("backend/models/production_model.pkl", "rb") as f:
        model = pickle.load(f)

    preds = model.predict(X)

    mae = mean_absolute_error(y, preds)
    r2 = r2_score(y, preds)

    print("📊 MODEL EVALUATION")
    print(f"MAE: ₹{mae:,.2f}")
    print(f"R² Score: {r2:.3f}")

if __name__ == "__main__":
    evaluate()
