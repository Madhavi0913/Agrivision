import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
import joblib
import os

# Features: crop_type, season, temperature, rainfall, area
# Target: yield_tons
def generate_dummy_data(n_samples=1000):
    np.random.seed(42)
    crops = ['Wheat', 'Rice', 'Maize', 'Tomato', 'Potato']
    seasons = ['Kharif', 'Rabi', 'Zaid']
    
    data = []
    for _ in range(n_samples):
        c = np.random.choice(crops)
        s = np.random.choice(seasons)
        temp = np.random.normal(loc=25, scale=5)
        rain = np.random.normal(loc=100, scale=40)
        area = np.random.uniform(1, 10)
        
        # Base yield dependent on crop
        base_yield = {'Wheat': 3, 'Rice': 4, 'Maize': 5, 'Tomato': 15, 'Potato': 20}[c]
        
        # Simple noise and factors
        yield_tons = area * base_yield * (temp / 25) * (rain / 100) + np.random.normal(0, 0.5)
        yield_tons = max(0.1, yield_tons) # Prevent negative
        
        data.append([c, s, temp, rain, area, yield_tons])
        
    return pd.DataFrame(data, columns=['crop_type', 'season', 'temperature', 'rainfall', 'area', 'yield_tons'])


def train_and_save_model():
    print("Generating simulated agricultural data...")
    df = generate_dummy_data(2000)
    
    X = df.drop('yield_tons', axis=1)
    y = df['yield_tons']
    
    # Preprocessing
    categorical_features = ['crop_type', 'season']
    numeric_features = ['temperature', 'rainfall', 'area']
    
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', StandardScaler(), numeric_features),
            ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_features)
        ])
    
    # Standard Pipeline: Preprocessing + Model
    print("Training standard Random Forest Regressor...")
    model_pipeline = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('model', RandomForestRegressor(n_estimators=100, random_state=42))
    ])
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model_pipeline.fit(X_train, y_train)
    
    score = model_pipeline.score(X_test, y_test)
    print(f"Model R^2 Score on test set: {score:.4f}")
    
    # Ensure models directory exists
    os.makedirs("../backend/models", exist_ok=True)
    
    model_path = "../backend/models/yield_model.pkl"
    joblib.dump(model_pipeline, model_path)
    print(f"Model saved to {model_path}")

if __name__ == "__main__":
    train_and_save_model()
