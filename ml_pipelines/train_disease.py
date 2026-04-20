import os
import json
import torch
import torch.nn as nn
import torch.optim as optim
from torchvision import datasets, transforms, models
import random

# Configuration
NUM_EPOCHS = 5
BATCH_SIZE = 16
LEARNING_RATE = 0.001
DATA_DIR = r"C:\Users\lenovo\.cache\kagglehub\datasets\arjuntejaswi\plant-village\versions\1\PlantVillage"
MODEL_SAVE_PATH = "../backend/models/disease_mobilenet.pth"
CLASS_MAP_PATH = "../backend/models/class_mapping.json"

def train_model():
    print("Using authentic Kaggle PlantVillage dataset at:", DATA_DIR)
    
    # 1. Setup PyTorch DataLoaders with heavy mobile-robust transforms
    transform = transforms.Compose([
        transforms.Resize((256, 256)),
        transforms.RandomResizedCrop(224, scale=(0.7, 1.0)), # Simulates mobile camera zooming
        transforms.RandomHorizontalFlip(),
        transforms.RandomRotation(15), # Simulates tilted phone holding
        transforms.ColorJitter(brightness=0.2, contrast=0.2), # Simulates varying mobile lighting
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
    ])
    
    full_dataset = datasets.ImageFolder(root=DATA_DIR, transform=transform)
    class_names = full_dataset.classes
    print(f"Discovered {len(class_names)} real classes: {class_names}")
    
    # Create an evenly distributed subset for fast CPU training
    # Taking 200 images from each class (total 3000 images) to force high accuracy
    class_indices = {c: [] for c in range(len(class_names))}
    for idx, (_, class_idx) in enumerate(full_dataset.samples):
        class_indices[class_idx].append(idx)
        
    subset_indices = []
    for c in range(len(class_names)):
        subset_indices.extend(random.sample(class_indices[c], min(200, len(class_indices[c]))))
        
    dataset = torch.utils.data.Subset(full_dataset, subset_indices)
    dataloader = torch.utils.data.DataLoader(dataset, batch_size=BATCH_SIZE, shuffle=True)
    
    print(f"Created subset of {len(dataset)} absolute real images for rapid local training.")
    
    # 3. Setup Pre-trained MobileNetV2
    print("Initializing MobileNetV2 and applying transfer learning...")
    from torchvision.models import MobileNet_V2_Weights
    model = models.mobilenet_v2(weights=MobileNet_V2_Weights.DEFAULT)
    
    # Freeze deep layers 
    for param in model.features.parameters():
        param.requires_grad = False
        
    # Replace classification head
    num_ftrs = model.classifier[1].in_features
    model.classifier[1] = nn.Linear(num_ftrs, len(class_names))
    
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.classifier.parameters(), lr=LEARNING_RATE)
    
    # 4. Training Loop (Simple subset loop)
    device = torch.device("cpu") # Default to CPU
    model.to(device)
    
    print("Starting Training Loop...")
    for epoch in range(NUM_EPOCHS):
        model.train()
        running_loss = 0.0
        for inputs, labels in dataloader:
            inputs, labels = inputs.to(device), labels.to(device)
            optimizer.zero_grad()
            outputs = model(inputs)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()
            running_loss += loss.item() * inputs.size(0)
        
        epoch_loss = running_loss / len(dataset)
        print(f"Epoch {epoch+1}/{NUM_EPOCHS} - Loss: {epoch_loss:.4f}")
        
    # 5. Save the real trained weights
    os.makedirs(os.path.dirname(MODEL_SAVE_PATH), exist_ok=True)
    torch.save(model.state_dict(), MODEL_SAVE_PATH)
    
    with open(CLASS_MAP_PATH, "w") as f:
        json.dump(class_names, f)
        
    print(f"Successfully trained and saved MobileNetV2 to {MODEL_SAVE_PATH}")
    print("Ready for predictions!")

if __name__ == "__main__":
    train_model()
