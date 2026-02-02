from fastapi import APIRouter
from pydantic import BaseModel
from services.predictor import predict_price

router = APIRouter(prefix="/api/v1")

class PropertyRequest(BaseModel):
    area: float
    bedrooms: int
    bathrooms: int
    age: int
    location: str
    property_type: str

@router.post("/predict")
def predict(request: PropertyRequest):
    price = predict_price(request.dict())
    return {"predicted_price": price}
