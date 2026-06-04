from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pandas as pd
from typing import Optional
import os
import numpy as np
from sklearn.ensemble import RandomForestRegressor

app = FastAPI(title="MAPAN Salary Predictor API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DATASET_PATH = "Job_Salary_Final Dataset.csv"

def clean_salary(salary_str):
    if pd.isna(salary_str):
        return None
    cleaned = str(salary_str).replace('Rp', '').replace(',', '').strip()
    try:
        return float(cleaned)
    except ValueError:
        return None

# Load dataset into memory on startup
if os.path.exists(DATASET_PATH):
    df_global = pd.read_csv(DATASET_PATH)
    if 'Gaji_Rata2' in df_global.columns:
        df_global['Gaji_Rata2'] = df_global['Gaji_Rata2'].apply(clean_salary)
    if 'Gaji_Rata2' in df_global.columns:
        df_global = df_global.dropna(subset=['Gaji_Rata2'])
else:
    df_global = pd.DataFrame()

class PredictionRequest(BaseModel):
    job_title: str
    location: str

@app.get("/api/salary-distribution")
def get_salary_distribution(
    job_title: Optional[str] = Query(None, description="Filter by job title"),
    location: Optional[str] = Query(None, description="Filter by location")
):
    if df_global.empty:
        return {"error": f"Dataset {DATASET_PATH} not found or empty"}
        
    try:
        df = df_global.copy()
            
        # Filtering
        if job_title and 'Judul Pekerjaan' in df.columns:
            df = df[df['Judul Pekerjaan'].str.contains(job_title, case=False, na=False)]
        if location and 'Lokasi' in df.columns:
            df = df[df['Lokasi'].str.contains(location, case=False, na=False)]
        
        # Formatting output
        result = df.rename(columns={
            'Judul Pekerjaan': 'job_title',
            'Perusahaan': 'company_name',
            'Lokasi': 'location',
            'Gaji_Rata2': 'mean_salary'
        })[['job_title', 'company_name', 'location', 'mean_salary']].to_dict(orient="records")
            
        return result
    except Exception as e:
        return {"error": str(e)}

@app.post("/api/predict-salary")
def predict_salary(req: PredictionRequest):
    # Mocking prediction with Scikit-learn Random Forest
    
    # Static dummy data for training the mock Random Forest
    # Features: [length of job title, length of location]
    # Target: Salary
    X_train = np.array([
        [10, 5],
        [15, 8],
        [20, 10],
        [25, 12]
    ])
    y_train = np.array([5000000, 8000000, 12000000, 15000000])
    
    rf = RandomForestRegressor(n_estimators=10, random_state=42)
    rf.fit(X_train, y_train)
    
    # Feature extraction from input
    feat_job = len(req.job_title)
    feat_loc = len(req.location)
    X_test = np.array([[feat_job, feat_loc]])
    
    predicted_val = rf.predict(X_test)[0]
    
    return {
        "job_title": req.job_title,
        "location": req.location,
        "predicted_salary": float(predicted_val),
        "note": "Mock prediction using RandomForestRegressor"
    }
