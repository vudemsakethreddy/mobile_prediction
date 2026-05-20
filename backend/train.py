
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder
from sklearn.preprocessing import StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

from sklearn.feature_selection import SelectKBest
from sklearn.feature_selection import f_regression

from sklearn.linear_model import LinearRegression
from sklearn.linear_model import Lasso
from sklearn.linear_model import Ridge
from sklearn.tree import DecisionTreeRegressor
from sklearn.svm import SVR
from sklearn.ensemble import RandomForestRegressor

from sklearn.metrics import mean_squared_error
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import r2_score
import joblib


df = pd.read_csv(
    "data/Mobiles Dataset (2025).csv",
    encoding_errors="ignore"
)

df

df.shape

cols = ['Mobile Weight','RAM','Front Camera','Back Camera','Battery Capacity','Screen Size']

for col in cols:
    df[col] = df[col].astype(str).str.extract(r"(\d+\.?\d*)")
    df[col] = pd.to_numeric(df[col], errors="coerce")


df['Launched Price (India)'] = (
    df['Launched Price (India)']
    .astype(str)
    .str.replace("INR", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.strip()
)

df['Launched Price (India)'] = pd.to_numeric(
    df['Launched Price (India)'],
    errors='coerce'
)

print(df['Launched Price (India)'].head())
print(df['Launched Price (India)'].dtype)

x=df.drop(['Launched Price (India)','Launched Price (Pakistan)','Launched Price (China)','Model Name','Launched Price (USA)','Launched Price (Dubai)'],axis=1)
y=df['Launched Price (India)']

num_cols = x.select_dtypes(include=['int64', 'float64']).columns
cat_cols = x.select_dtypes(include=['object']).columns

numeric_pipeline = Pipeline([
    ('imputer', SimpleImputer(strategy='mean')),
    ('scaler', StandardScaler())
])

categorical_pipeline = Pipeline([
    ('imputer', SimpleImputer(strategy='most_frequent')),
    ('encoder', OneHotEncoder(handle_unknown='ignore'))
])

preprocessor = ColumnTransformer([
    ('num', numeric_pipeline, num_cols),
    ('cat', categorical_pipeline, cat_cols)
])

X_train, X_test, y_train, y_test = train_test_split(
    x,
    y,
    test_size=0.2,
    random_state=42
)

models = {
    'Linear Regression': LinearRegression(),
    'Lasso Regression (L1)': Lasso(alpha=0.1),
    'Ridge Regression (L2)': Ridge(alpha=1.0),
    'Decision Tree': DecisionTreeRegressor(random_state=42),
    'Random Forest': RandomForestRegressor(), 
    
    'SVR': SVR(),
}

results = []
best_score = -1
best_model = None
best_model_name = ""

for name, model in models.items():

    pipeline = Pipeline([
        ('preprocessing', preprocessor),

        ('model', model)
    ])

    pipeline.fit(X_train, y_train)
    y_pred = pipeline.predict(X_test)

    r2 = r2_score(y_test, y_pred)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))

    results.append((name, round(r2, 4), round(rmse, 4)))

    if r2 > best_score:
        best_score = r2
        best_model = pipeline
        best_model_name = name

import pandas as pd
results_df = pd.DataFrame(results, columns=['model', 'r2 score', 'rmse'])

print(results_df)
print("\nBest model:", best_model_name)

if r2>best_score:
    best_score=r2
    best_model=model
    best_model_name=name

print('\n best_score',best_score)
print('\n best_model',best_model)
print('\n best_model_name',best_model_name)

joblib.dump(best_model,"model.pkl")