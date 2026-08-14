Power Plant Energy Output Prediction

An end-to-end machine learning project that predicts electrical power output of a Combined Cycle Power Plant using ambient operating conditions.

The project covers the complete ML workflow:

Data Analysis → Model Training → Model Comparison → Hyperparameter Tuning → FastAPI → Automated Testing → Docker

Project Overview

The model predicts electrical power output (PE) from four input features:

Feature

Description

AT

Ambient Temperature

V

Exhaust Vacuum

AP

Ambient Pressure

RH

Relative Humidity

PE

Electrical Power Output (target)

The dataset contains 9,568 observations.

Dataset

Dataset: Combined Cycle Power Plant dataset (Folds5x2_pp.xlsx).

The dataset contains measurements collected from a combined-cycle power plant over several years.

The raw dataset is stored locally under:

data/raw/Folds5x2_pp.xlsx

Machine Learning Workflow

1. Exploratory Data Analysis

The project investigates:

Dataset shape and data types

Missing values

Descriptive statistics

Feature correlations

Feature vs. target relationships

Actual vs. predicted values

2. Train/Test Split

The dataset is split into:

80% training data

20% test data

9,568 observations
       │
       ├── Training: 7,654
       │
       └── Test:     1,914

The test set is kept separate for final evaluation.

3. Models Compared

We evaluated four approaches:

Linear Regression

Ridge Regression

Random Forest Regressor

XGBoost Regressor

4. Model Performance

Model

MAE ↓

RMSE ↓

R² ↑

Linear Regression

3.596

4.503

0.9301

Ridge

3.596

4.503

0.9301

Random Forest

2.314

3.230

0.9640

XGBoost Baseline

2.155

2.991

0.9692

Tuned XGBoost

2.067

2.896

0.9711

Final Model

The final model is a tuned XGBRegressor.

Hyperparameters selected using randomized search with 5-fold cross-validation:

n_estimators      = 820
learning_rate     = 0.02268
max_depth         = 9
min_child_weight  = 1
subsample         = 0.93167
colsample_bytree  = 0.86281

Final held-out test performance:

MAE  = 2.067
RMSE = 2.896
R²   = 0.9711

R² is a regression metric and should not be described as "97.1% accuracy."

Feature Importance

The XGBoost model identified Ambient Temperature (AT) as the dominant feature.

AT    0.9145
V     0.0548
AP    0.0153
RH    0.0153

Feature importance describes how useful features were to the trained model; it does not imply causation.

API

The trained model is exposed through a FastAPI REST API.

Health Check

GET /health

Response:

{
  "status": "ok"
}

Prediction

POST /predict

Request:

{
  "AT": 20.5,
  "V": 50.2,
  "AP": 1015.3,
  "RH": 70.1
}

Response:

{
  "predicted_power_output": 457.0941467285156
}

Swagger Documentation

When the API is running, interactive API documentation is available at:

http://127.0.0.1:8000/docs

Project Structure

Power Plant Energy Output Prediction/
│
├── api/
│   ├── __init__.py
│   ├── main.py
│   ├── predictor.py
│   └── schemas.py
│
├── data/
│   └── raw/
│       └── Folds5x2_pp.xlsx
│
├── models/
│   └── power_plant_xgb.joblib
│
├── notebooks/
│   └── 01_data_exploration.ipynb
│
├── tests/
│   └── test_api.py
│
├── .dockerignore
├── .gitignore
├── Dockerfile
├── pyproject.toml
├── requirements.txt
└── README.md

Local Setup

1. Clone the repository

git clone <YOUR_GITHUB_REPOSITORY_URL>
cd "Power Plant Energy Output Prediction"

2. Create a virtual environment

python3 -m venv .venv
source .venv/bin/activate

3. Install dependencies

python -m pip install -r requirements.txt

4. Start the API

uvicorn api.main:app --reload

Open:

http://127.0.0.1:8000/docs

Running Tests

Run:

pytest -v

The project includes tests for:

Health endpoint

Valid prediction request

Invalid input validation

Expected result:

3 passed

Docker

Build the image:

docker build -t power-plant-api .

Run the container:

docker run --rm -p 8000:8000 power-plant-api

Then open:

http://localhost:8000/docs

Technologies

Python

Pandas

NumPy

Scikit-learn

XGBoost

Matplotlib

Seaborn

Jupyter

FastAPI

Pydantic

Pytest

Docker

Joblib

Key ML Concepts Practiced

Exploratory Data Analysis

Correlation analysis

Train/test splitting

Multiple Linear Regression

Ridge Regression and regularization

Tree-based models

Random Forest

Gradient Boosting

XGBoost

Feature importance

Hyperparameters vs. model parameters

Randomized hyperparameter search

5-fold cross-validation

MAE

RMSE

R²

Model serialization

ML inference APIs

API validation

Automated API testing

Containerization

Future Improvements

Possible next steps:

Add model monitoring

Add prediction logging

Add structured API error handling

Add CI/CD with GitHub Actions

Deploy the API to a cloud platform

Add a small frontend for interactive predictions

Add experiment tracking

Add model versioning

Author

Suraj Pandey

Backend Developer transitioning into AI/ML Engineering.