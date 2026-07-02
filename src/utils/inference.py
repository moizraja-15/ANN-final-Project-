"""Inference utilities for model predictions"""

import torch
import torch.nn.functional as F
from torchvision import transforms
from PIL import Image
import numpy as np


def get_transform():
    """Get preprocessing transform"""
    return transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize(
            mean=[0.485, 0.456, 0.406],
            std=[0.229, 0.224, 0.225]
        ),
    ])


def preprocess_image(image: Image.Image) -> torch.Tensor:
    """
    Preprocess image for model inference
    
    Args:
        image: PIL Image
    
    Returns:
        Preprocessed image tensor
    """
    transform = get_transform()
    return transform(image)


def predict(model, image: Image.Image, device: str = 'cpu'):
    """
    Make prediction on single image
    
    Args:
        model: PyTorch model
        image: PIL Image
        device: Device to run on
    
    Returns:
        dict with prediction results
    """
    model.eval()
    
    # Preprocess
    image_tensor = preprocess_image(image).unsqueeze(0).to(device)
    
    # Inference
    with torch.no_grad():
        logits = model(image_tensor)
        probabilities = F.softmax(logits, dim=1)
    
    # Get results
    confidence, predicted_idx = torch.max(probabilities, 1)
    
    return {
        'predicted_class': predicted_idx.item(),
        'confidence': confidence.item(),
        'probabilities': probabilities[0].cpu().numpy(),
    }


def predict_batch(model, images: list, device: str = 'cpu'):
    """
    Make predictions on multiple images
    
    Args:
        model: PyTorch model
        images: List of PIL Images
        device: Device to run on
    
    Returns:
        List of prediction results
    """
    model.eval()
    results = []
    
    for image in images:
        result = predict(model, image, device)
        results.append(result)
    
    return results
