import pickle
import pandas as pd

def test_model_load():
    with open("backend/models/production_model.pkl", "rb") as f:
        model = pickle.load(f)

    sample = pd.DataFrame([{
        "area": 1200,
        "bedrooms": 3,
        "bathrooms": 2,
        "age": 5,
        "location": "City Center",
        "property_type": "Apartment"
    }])

    prediction = model.predict(sample)
    assert prediction[0] > 0
