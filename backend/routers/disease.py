from fastapi import APIRouter, File, UploadFile, Form
from pydantic import BaseModel
import io
import os
import json
import torch
import torchvision.transforms as transforms
from PIL import Image

router = APIRouter()

# Load Knowledge Base
KB_PATH = "data/knowledge_base.json"
kb_data = {}
if os.path.exists(KB_PATH):
    with open(KB_PATH, "r") as f:
        kb_data = json.load(f)

# Load Real PyTorch Model
MODEL_PATH = "models/disease_mobilenet.pth"
CLASS_MAPPING = "models/class_mapping.json"

disease_classes = []
if os.path.exists(CLASS_MAPPING):
    with open(CLASS_MAPPING, "r") as f:
        disease_classes = json.load(f)

# Initialize bare MobileNetV2 architecture
model = None
if os.path.exists(MODEL_PATH) and len(disease_classes) > 0:
    try:
        from torchvision.models import mobilenet_v2
        model = mobilenet_v2()
        import torch.nn as nn
        model.classifier[1] = nn.Linear(model.last_channel, len(disease_classes))
        model.load_state_dict(torch.load(MODEL_PATH))
        model.eval()
    except Exception as e:
        print(f"Model load failed: {e}")
        model = None

# Standard ImageNet transforms perfectly synced with training dataset pipeline
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
])

@router.post("/predict")
async def predict_disease_endpoint(file: UploadFile = File(...), user_id: str = Form(None)):
    contents = await file.read()
    
    # Real ML Inference Pipeline Strict Check
    if model is None:
        return {
            "disease_name": "Model Not Trained",
            "severity": "Unknown",
            "confidence": 0.0,
            "treatments": ["Please run train_disease.py to download and train the model first."],
            "organic_methods": []
        }
        
    try:
        image = Image.open(io.BytesIO(contents)).convert("RGB")
        tensor = transform(image).unsqueeze(0) # Add batch dimension
        
        with torch.no_grad():
            outputs = model(tensor)
            probabilities = torch.nn.functional.softmax(outputs, dim=1)
            top_prob, top_class = torch.max(probabilities, 1)
            
            predicted_class = disease_classes[top_class.item()]
            confidence = round(float(top_prob.item()), 3)
    except Exception as e:
        print(f"Inference error: {e}")
        return {"error": str(e)}
    
    # Lookup in KB
    result = kb_data.get(predicted_class, kb_data.get("Unknown"))
    result["confidence"] = confidence
    
    from datetime import datetime, timezone
    import uuid
    from database import disease_history
    
    try:
        disease_history.insert_one({
            "id": str(uuid.uuid4()),
            "user_id": user_id,
            "date": datetime.now(timezone.utc).isoformat(),
            "disease": result["disease_name"],
            "severity": result["severity"]
        })
    except Exception as e:
        print(f"Failed to log history: {e}")
        
    return result
