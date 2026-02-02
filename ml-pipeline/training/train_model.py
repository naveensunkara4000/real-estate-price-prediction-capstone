import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from xgboost import XGBRegressor

def train():
    df = pd.read_csv("ml-pipeline/data/house_prices.csv")

    print(" Columns in dataset:", df.columns.tolist())

    target_column = "price"  

    if target_column not in df.columns:
        raise ValueError(f"Target column '{target_column}' not found in dataset")

    X = df.drop(target_column, axis=1)
    y = df[target_column]

    num_features = ["area", "bedrooms", "bathrooms", "age"]
    cat_features = ["location", "property_type"]

    preprocessor = ColumnTransformer([
        ("num", StandardScaler(), num_features),
        ("cat", OneHotEncoder(handle_unknown="ignore"), cat_features)
    ])

    pipeline = Pipeline([
        ("preprocessor", preprocessor),
        ("model", XGBRegressor(
            n_estimators=200,
            learning_rate=0.1,
            max_depth=6,
            random_state=42
        ))
    ])

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    pipeline.fit(X_train, y_train)

    with open("backend/models/production_model.pkl", "wb") as f:
        pickle.dump(pipeline, f)

    print(" Model trained and saved successfully")

if __name__ == "__main__":
    train()
