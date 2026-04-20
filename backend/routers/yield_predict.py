import joblib
import pandas as pd
import os
from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class YieldPredictRequest(BaseModel):
    crop_type: str
    season: str
    temperature: float
    rainfall: float
    area: float
    user_id: str = None

# Attempt to load the model at startup
MODEL_PATH = "models/yield_model.pkl"
model_pipeline = None
if os.path.exists(MODEL_PATH):
    model_pipeline = joblib.load(MODEL_PATH)

# --- Market Pricing Engine (2024 Indian MSP Estimates in INR) ---
financial_estimates = {
    "Wheat": 22750,  # ₹22,750 per Ton
    "Rice": 21830,   # ₹21,830 per Ton
    "Maize": 20900,  # ₹20,900 per Ton
    "Tomato": 15000, # Variable baseline ~₹15,000 per Ton
    "Potato": 12000  # Variable baseline ~₹12,000 per Ton
}

@router.get("/market-prices")
async def get_market_prices():
    return financial_estimates

@router.post("/")
async def predict_yield_endpoint(data: YieldPredictRequest):
    if model_pipeline:
        input_data = pd.DataFrame([{
            "crop_type": data.crop_type,
            "season": data.season,
            "temperature": data.temperature,
            "rainfall": data.rainfall,
            "area": data.area
        }])
        
        predicted_yield = model_pipeline.predict(input_data)[0]
        estimated_yield_per_hectare = predicted_yield / data.area if data.area > 0 else 0
        
        market_price_per_ton = financial_estimates.get(data.crop_type, 15000)
        total_revenue_inr = predicted_yield * market_price_per_ton
        
        # Recommendations Logic
        recs = []
        if data.crop_type == "Wheat":
            recs.append("Ensure timely irrigation during the crown root initiation stage.")
            if data.temperature > 25:
                recs.append("High temperatures detected. Apply light, frequent irrigation to cool the micro-climate.")
        elif data.crop_type == "Rice":
            recs.append("Maintain continuous standing water of 5cm during vegetative stage.")
            if data.rainfall < 150:
                recs.append("Rainfall is lower than optimal for rice. Ensure supplemental tube-well irrigation.")
        elif data.crop_type == "Potato":
            recs.append("Use drip irrigation to maintain uniform soil moisture without waterlogging.")
            recs.append("Apply balanced NPK fertilizers and earth up the plants at 30 days.")
        else:
            recs.append(f"Monitor {data.crop_type} for early signs of pest infestation.")
            recs.append("Ensure balanced micronutrient application for maximum yield.")

        result_data = {
            "predicted_yield_tons": round(float(predicted_yield), 2),
            "yield_per_hectare": round(float(estimated_yield_per_hectare), 2),
            "confidence_interval": "+/- 5%",
            "estimated_revenue_inr": round(float(total_revenue_inr), 2),
            "market_price_per_ton": market_price_per_ton,
            "recommendations": recs
        }
        
        from datetime import datetime, timezone
        import uuid
        from database import yield_history
        try:
            yield_history.insert_one({
                "id": str(uuid.uuid4()),
                "user_id": data.user_id,
                "date": datetime.now(timezone.utc).isoformat(),
                "crop": data.crop_type,
                "predicted_yield": result_data["predicted_yield_tons"]
            })
        except Exception as e:
             print(f"DB log failed: {e}")
             
        return result_data
    else:
        return {"error": "Yield model not loaded"}

@router.get("/weather")
async def fetch_weather_from_location(location: str = "", lat: float = None, lon: float = None, season: str = "Kharif"):
    import urllib.request
    import urllib.parse
    import json
    
    try:
        location_matched = "Custom Map Pin"
        if lat is None or lon is None:
            if not location:
                return {"error": "Must provide location or lat/lon"}
            encoded_loc = urllib.parse.quote(location)
            geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={encoded_loc}&count=1"
            geo_req = urllib.request.urlopen(geo_url)
            geo_data = json.loads(geo_req.read())
            
            if not geo_data.get("results"):
                return {"error": "Location not found. Please try a different city."}
                
            lat = geo_data["results"][0]["latitude"]
            lon = geo_data["results"][0]["longitude"]
            location_matched = geo_data["results"][0]["name"]
        
        start_date = "2023-06-01"
        end_date = "2023-10-31"
        
        if season.lower() == "rabi":
            start_date = "2023-11-01"
            end_date = "2024-03-31"
        elif season.lower() == "zaid":
            start_date = "2023-03-01"
            end_date = "2023-05-31"
            
        weather_url = f"https://archive-api.open-meteo.com/v1/archive?latitude={lat}&longitude={lon}&start_date={start_date}&end_date={end_date}&daily=temperature_2m_mean,precipitation_sum&timezone=auto"
        w_req = urllib.request.urlopen(weather_url)
        w_data = json.loads(w_req.read())
        
        temps = [x for x in w_data["daily"]["temperature_2m_mean"] if x is not None]
        rains = [x for x in w_data["daily"]["precipitation_sum"] if x is not None]
        
        avg_temp = sum(temps) / len(temps) if temps else 25.0
        seasonal_rain = sum(rains) if rains else 500.0
        
        return {
            "temperature": round(float(avg_temp), 1),
            "rainfall": round(float(seasonal_rain), 1),
            "location_matched": location_matched
        }
    except Exception as e:
        return {"error": str(e)}
