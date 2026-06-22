import torch
import torchvision.models as models
import cv2

# Load Pretrained ResNet50
model = models.resnet50(weights="DEFAULT")

# Freeze layers
for param in model.parameters():
    param.requires_grad = False

# Replace final layer
model.fc = torch.nn.Linear(model.fc.in_features, 2)

print("Wafer Defect Detector Ready!")
print("Classes: Healthy, Cracked")