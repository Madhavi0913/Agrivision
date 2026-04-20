from fastapi import APIRouter
from database import disease_history as dh_collection, yield_history as yh_collection

router = APIRouter()

@router.get("/")
async def get_history(user_id: str = None):
    # Fetch from real MongoDB collections
    # Sort by date descending to show newest first
    query = {}
    if user_id:
        query["user_id"] = user_id
        
    dh_cursor = dh_collection.find(query, {"_id": 0}).sort("date", -1).limit(20)
    yh_cursor = yh_collection.find(query, {"_id": 0}).sort("date", -1).limit(20)
    
    return {
        "disease_history": list(dh_cursor),
        "yield_history": list(yh_cursor)
    }

@router.get("/analytics")
async def get_analytics():
    total_disease = dh_collection.count_documents({})
    total_yield = yh_collection.count_documents({})
    
    # Complete Disease Distribution for PieChart
    disease_pipeline = [
        {"$group": {"_id": "$disease", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}}
    ]
    disease_dist = list(dh_collection.aggregate(disease_pipeline))
    top_disease = disease_dist[0]["_id"] if disease_dist else "N/A"
    
    # Complete Yield Distribution for BarChart
    yield_pipeline = [
        {"$group": {"_id": "$crop", "avg_yield": {"$avg": "$predicted_yield"}}}
    ]
    yield_dist = list(yh_collection.aggregate(yield_pipeline))
    
    return {
        "total_disease_scans": total_disease,
        "total_yield_predictions": total_yield,
        "most_frequent_disease": top_disease,
        "total_interactions": total_disease + total_yield,
        "disease_distribution": [{"name": d["_id"].replace('_', ' '), "value": d["count"]} for d in disease_dist],
        "yield_distribution": [{"name": y["_id"], "avg_yield": round(y["avg_yield"], 1)} for y in yield_dist]
    }

@router.get("/alerts")
async def get_outbreak_alerts():
    import datetime
    # Look back artificially for outbreaks (capstone demo scope)
    # We will search for any High or Critical severity diseases that appear multiple times
    pipeline = [
        {"$match": {"severity": {"$in": ["High", "Critical", "Moderate"]}}},
        {"$group": {"_id": "$disease", "count": {"$sum": 1}, "last_seen": {"$max": "$date"}}},
        {"$match": {"count": {"$gte": 2}}},
        {"$sort": {"count": -1}},
        {"$limit": 1}
    ]
    alert_dist = list(dh_collection.aggregate(pipeline))
    
    if alert_dist:
        disease_name = alert_dist[0]["_id"].replace('_', ' ')
        count = alert_dist[0]["count"]
        return {"alert": True, "message": f"BIOLOGICAL THREAT DETECTED: Intensive outbreak of {disease_name} identified. {count} farms affected recently.", "severity": "CRITICAL"}
    
    return {"alert": False}
