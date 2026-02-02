# 🏢 Real Estate Price Prediction System (Capstone Project)

An end-to-end, production-ready **Real Estate Price Prediction System** built as a **Data Science Capstone Project**.  
This project integrates **Machine Learning**, **FastAPI backend**, and a **React frontend** to deliver real-time property price predictions through a clean, modern web interface.

---

## 📌 Project Overview

The goal of this project is to predict real estate property prices based on multiple features such as:
- Area (sq. ft)
- Number of bedrooms and bathrooms
- Property age
- Location
- Property type

The system is designed following **industry best practices**, including modular architecture, API-driven design, and separation of concerns between ML, backend, and frontend layers.

---

## 🎯 Key Features

-  Machine Learning model using **XGBoost**
-  RESTful API built with **FastAPI**
-  Interactive **React (Vite)** frontend
-  Real-time predictions via API integration
-  Modular ML pipeline for training & evaluation
-  Clean UI with responsive layout
-  Production-ready project structure
-  Easy local deployment

---

## 🧠 Technology Stack

###  Machine Learning
- Python
- Pandas, NumPy
- Scikit-learn
- XGBoost

###  Backend
- FastAPI
- Pydantic
- Uvicorn

###  Frontend
- React (Vite)
- JavaScript (JSX)
- HTML & CSS

###  DevOps / Tools
- Git & GitHub
- REST APIs
- Virtual Environments

---

## 📁 Project Structure

```bash
capstone-project/
│
├── backend/ # FastAPI Backend
│ ├── api/
│ │ ├── app.py # FastAPI app entry
│ │ ├── routes.py # API routes
│ │ └── auth.py # (optional) authentication
│ │
│ ├── services/
│ │ └── predictor.py # Business logic
│ │
│ ├── models/
│ │ └── production_model.pkl # Trained ML model
│ │
│ ├── database/
│ │ └── schema.py # Future-ready DB schema
│ │
│ └── main.py # Backend launcher
│
├── frontend/ # React Frontend
│ ├── public/
│ │ └── index.html
│ │
│ ├── src/
│ │ ├── components/
│ │ │ ├── PriceForm.jsx
│ │ │ ├── ResultCard.jsx
│ │ │ └── Navbar.jsx
│ │ │
│ │ ├── pages/
│ │ │ └── Dashboard.jsx
│ │ │
│ │ ├── services/
│ │ │ └── api.js
│ │ │
│ │ ├── App.jsx
│ │ ├── main.jsx
│ │ └── styles.css
│ │
│ └── package.json
│
├── ml-pipeline/ # ML Pipeline
│ ├── data/
│ │ └── house_prices.csv
│ │
│ ├── training/
│ │ └── train_model.py
│ │
│ └── evaluation/
│ └── evaluate_model.py
│
├── infrastructure/
│ ├── docker/
│ │ └── Dockerfile
│ └── docker-compose.yml
│
├── monitoring/
│ ├── logging.conf
│ └── metrics.md
│
├── tests/
│ ├── test_api.py
│ └── test_model.py
│
├── .gitignore
│
├── requirements.txt
```

## ⚙️ Setup Instructions

###  Clone Repository
```bash
git clone https://github.com/your-username/real-estate-price-prediction-capstone.git
cd capstone-project
```
### 2️ Backend Setup (FastAPI)
```bash
cd backend
python -m venv venv
venv\Scripts\activate      # Windows
pip install -r ../requirements.txt
uvicorn api.app:app --reload
```
Backend will run at:
```
http://127.0.0.1:8000
```
Swagger UI: 
```
http://127.0.0.1:8000/docs
```
### 3️ Frontend Setup (React)

```
cd frontend
npm install
npm run dev
```
Frontend will run at:
```
http://localhost:5173
```
### 🔌 API Usage

  ## 🔹 Predict Price Endpoint
  
POST
```
/api/v1/predict
```
Request Body
```
  {
  "area": 1200,
  "bedrooms": 3,
  "bathrooms": 2,
  "age": 5,
  "location": "City Center",
  "property_type": "Apartment"
}
```
Response
```
  {
  "predicted_price": 20127514
}
```
### 📊 Sample Output
```
🏠 Real Estate Price Prediction
--------------------------------
Area: 1200 sqft
Bedrooms: 3
Bathrooms: 2
Age: 5 years
Location: City Center
Property Type: Apartment

Estimated Price: ₹20,127,514
```
### 🧪 Testing
```
pytest tests/
```
Includes:
 - API tests
 - Model prediction tests

### 🚀 Business Value
 - Helps buyers and sellers estimate fair property prices
 - Reduces manual valuation effort
 - Demonstrates end-to-end ML system design
 - Scalable for real-world deployment

### 📈 Future Enhancements
 - Database integration (PostgreSQL)
 - Authentication & user accounts
 - Prediction history tracking
 - Advanced feature engineering
 - Cloud deployment (AWS / Azure)
 - CI/CD pipeline

### 👨‍💻 Author
  Sunkara Naveen
  Data Science Intern
  Capstone Project – Month 6
  Industry-Ready ML & Full-Stack System
