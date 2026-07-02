"""FastAPI application for model serving"""

import os
import sys
import torch
import torch.nn.functional as F
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from PIL import Image
from io import BytesIO
from pathlib import Path
import logging

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from training.model_v2 import PlantDiseaseDetectorV2
from utils.config import Config, PLANT_CLASSES
from utils.inference import preprocess_image

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize app
app = FastAPI(
    title="Plant Disease Detection API",
    description="Detect plant diseases using deep learning models",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global variables
config = Config()
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
model = None


def load_model():
    """Load the best trained model"""
    global model
    
    model_path = config.MODEL_V2_PATH
    
    if not os.path.exists(model_path):
        logger.warning(f"Model not found at {model_path}")
        logger.info("Using Model V1 instead...")
        model_path = config.MODEL_V1_PATH
    
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"No model found at {model_path}")
    
    logger.info(f"Loading model from {model_path}")
    
    model = PlantDiseaseDetectorV2(
        num_classes=15,
        pretrained=True
    ).to(device)
    
    state_dict = torch.load(model_path, map_location=device)
    model.load_state_dict(state_dict)
    model.eval()
    
    logger.info("✅ Model loaded successfully")


@app.on_event("startup")
async def startup_event():
    """Load model on startup"""
    try:
        load_model()
    except Exception as e:
        logger.error(f"Failed to load model: {e}")


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Plant Disease Detection API",
        "version": "1.0.0",
        "endpoints": {
            "health": "/health",
            "docs": "/docs",
            "predict": "/predict",
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    if model is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    return {
        "status": "healthy",
        "model_loaded": model is not None,
        "device": str(device),
    }


@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    """
    Predict plant disease from image
    
    Args:
        file: Image file (JPG, PNG, etc.)
    
    Returns:
        Prediction with class name, confidence, and disease info
    """
    if model is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    try:
        # Read image
        contents = await file.read()
        image = Image.open(BytesIO(contents)).convert('RGB')
        
        # Preprocess
        image_tensor = preprocess_image(image).unsqueeze(0).to(device)
        
        # Inference
        with torch.no_grad():
            logits = model(image_tensor)
            probabilities = F.softmax(logits, dim=1)
            confidence, predicted_idx = torch.max(probabilities, 1)
        
        predicted_idx = predicted_idx.item()
        confidence = confidence.item()
        
        # Get class name
        class_name = PLANT_CLASSES.get(predicted_idx, "Unknown")
        
        # Check if healthy
        is_healthy = "healthy" in class_name.lower()
        
        return {
            "success": True,
            "class": class_name,
            "confidence": round(confidence, 4),
            "is_healthy": is_healthy,
            "model_version": "v2",
            "class_index": predicted_idx,
            "all_probabilities": {
                PLANT_CLASSES.get(i, "Unknown"): round(float(probabilities[0][i]), 4)
                for i in range(len(PLANT_CLASSES))
            }
        }
    
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/predict-batch")
async def predict_batch(files: list[UploadFile] = File(...)):
    """
    Predict plant disease from multiple images
    
    Args:
        files: List of image files
    
    Returns:
        List of predictions
    """
    if model is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    results = []
    
    for file in files:
        try:
            contents = await file.read()
            image = Image.open(BytesIO(contents)).convert('RGB')
            
            # Preprocess
            image_tensor = preprocess_image(image).unsqueeze(0).to(device)
            
            # Inference
            with torch.no_grad():
                logits = model(image_tensor)
                probabilities = F.softmax(logits, dim=1)
                confidence, predicted_idx = torch.max(probabilities, 1)
            
            predicted_idx = predicted_idx.item()
            confidence = confidence.item()
            class_name = PLANT_CLASSES.get(predicted_idx, "Unknown")
            
            results.append({
                "filename": file.filename,
                "success": True,
                "class": class_name,
                "confidence": round(confidence, 4),
                "is_healthy": "healthy" in class_name.lower(),
            })
        
        except Exception as e:
            results.append({
                "filename": file.filename,
                "success": False,
                "error": str(e)
            })
    
    return {"results": results}


@app.get("/model-info")
async def model_info():
    """Get model information"""
    if model is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    info = model.get_model_info()
    
    return {
        **info,
        "device": str(device),
        "classes": PLANT_CLASSES,
    }


if __name__ == "__main__":
    uvicorn.run(
        app,
        host=config.FASTAPI_HOST,
        port=config.FASTAPI_PORT,
        log_level="info"
    )
