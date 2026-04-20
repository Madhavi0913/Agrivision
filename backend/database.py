from pymongo import MongoClient
import os

# Default MongoDB connection for local dev
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
client = MongoClient(MONGO_URI)

db = client["agrivision"]

# Collections
disease_history = db["disease_history"]
yield_history = db["yield_history"]
