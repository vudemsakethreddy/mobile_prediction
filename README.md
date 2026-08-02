# Mobile Price Prediction System

A Mobile Price Prediction System built using FastAPI, Streamlit, Scikit-learn, Pandas, and NumPy.

This project predicts the **estimated price of a mobile phone** based on its specifications using machine learning regression algorithms. Users can enter mobile specifications through a Streamlit interface, and the trained model predicts the expected mobile price instantly.

---

# Features

##  Data Preprocessing

- Handle missing values
- Remove duplicate records
- Data cleaning
- Feature engineering
- Feature scaling
- Train-test split

---
## Regression Models

The following regression algorithms were trained and compared:

- Linear Regression
- Ridge Regression
- Lasso Regression
- Decision Tree Regressor
- Random Forest Regressor
- svr


---

##  Model Evaluation

The models were evaluated using:

- R² Score
- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)

---

##  Prediction System

Users can enter mobile specifications and instantly receive:

- Predicted Mobile Price
- Estimated Price

---

# Tech Stack

### Backend

- FastAPI
- Python
- Scikit-learn

### Frontend

- Streamlit

### Machine Learning

- Linear Regression
- Random Forest Regressor
- Lasso and Ridge Regressor
- svr
- decision tree Regressor

### Data Processing

- Pandas
- NumPy

### Data Visualization

- Matplotlib
- Seaborn

---

#  Project Structure

```text
MOBILE_PRICE_PREDICTION/
│
├── backend/
│   ├── app.py                    
│   ├── train.py                   
│   └── model.pkl                  
│
├── data/
│   └── mobile_price_dataset.csv   
├── frontend/
│   └── streamlit_app.py          
│
└── README.md                      
```

---

#  Project Workflow

```text
Mobile Dataset
      │
      ▼
Data Preprocessing
      │
      ▼
Exploratory Data Analysis
      │
      ▼
Feature Engineering
      │
      ▼
Regression Model Training
      │
      ▼
Model Evaluation
      │
      ▼
Best Model Selection
      │
      ▼
Save Trained Model
      │
      ▼
FastAPI Backend
      │
      ▼
Streamlit Frontend
      │
      ▼
Mobile Price Prediction
```

---

#  Installation

##  Clone Repository

```bash
git clone https://github.com/yourusername/Mobile-Price-Prediction.git

cd Mobile-Price-Prediction
```

---

## 2️ Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## 3️ Install Required Libraries

```bash
pip install fastapi streamlit pandas numpy scikit-learn matplotlib seaborn uvicorn
```

---

# Run Backend

```bash
cd backend

uvicorn app:app --reload
```

Backend URL

```
http://127.0.0.1:8000
```

---

# Run Frontend

```bash
cd frontend

streamlit run streamlit_app.py
```

Frontend URL

```
http://localhost:8501
```

---

# Input Features

The prediction model uses the following mobile specifications:

- Brand
- RAM (GB)
- Internal Storage (GB)
- Battery Capacity (mAh)
- Screen Size (Inches)
- Processor
- Rear Camera (MP)
- Front Camera (MP)
- Operating System


---

# Prediction Output

The model predicts:

- Estimated Mobile Price (₹)

---

# Model Performance

The regression models are evaluated using:

| Metric | Description |
|----------|------------|
| R² Score | Measures model accuracy |
| MAE | Mean Absolute Error |
| MSE | Mean Squared Error |
| RMSE | Root Mean Squared Error |

**Best Model: Random Forest Regressor 

---

# Dataset

The dataset contains mobile phone specifications, including:

- Brand
- RAM
- Internal Storage
- Battery Capacity
- Screen Size
- Processor
- Rear Camera
- Front Camera
- Operating System
- 5G Support
- Mobile Price

---

# Future Enhancements

- Deep Learning Models
- Mobile Recommendation System
- Cloud Deployment
- User Authentication
- Dashboard Analytics
- Explainable AI (SHAP)
- Prediction History
- REST API Documentation
- Price Trend Analysis

---

# Learning Outcomes

This project demonstrates:

- Data Preprocessing
- Exploratory Data Analysis (EDA)
- Regression Algorithms
- Feature Engineering
- Model Evaluation
- FastAPI API Development
- Streamlit Application Development
- Machine Learning Model Deployment
- End-to-End Regression Pipeline

---

#  Author

**Saketh Reddy Vudem**

AI & Machine Learning Enthusiast

### Skills

- Python
- Machine Learning
- FastAPI
- Streamlit
- Scikit-learn
- Pandas
- NumPy
- Regression Models
- Data Visualization
- Model Deployment

---

