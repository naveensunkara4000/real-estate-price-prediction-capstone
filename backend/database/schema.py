from sqlalchemy import Column, Integer, Float, String, DateTime
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class PropertyPrediction(Base):
    __tablename__ = "property_predictions"

    id = Column(Integer, primary_key=True, index=True)
    area = Column(Float)
    bedrooms = Column(Integer)
    bathrooms = Column(Integer)
    age = Column(Integer)
    location = Column(String)
    property_type = Column(String)
    predicted_price = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)
