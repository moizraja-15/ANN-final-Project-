"""Configuration for training and inference"""

import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Configuration class for all settings"""
    
    # Paths
    BASE_DIR = Path(__file__).parent.parent.parent
    DATA_PATH = os.getenv('DATA_PATH', str(BASE_DIR / 'data'))
    MODELS_PATH = os.getenv('MODELS_PATH', str(BASE_DIR / 'models'))
    
    # Training
    BATCH_SIZE = int(os.getenv('BATCH_SIZE', 32))
    LEARNING_RATE = float(os.getenv('LEARNING_RATE', 0.001))
    EPOCHS = int(os.getenv('EPOCHS', 30))
    DROPOUT_RATE = float(os.getenv('DROPOUT_RATE', 0.5))
    NUM_CLASSES = int(os.getenv('NUM_CLASSES', 15))
    
    # Model paths
    MODEL_V1_PATH = os.path.join(MODELS_PATH, 'model_v1_best.pth')
    MODEL_V2_PATH = os.path.join(MODELS_PATH, 'model_v2_best.pth')
    
    # MLflow
    MLFLOW_TRACKING_URI = os.getenv('MLFLOW_TRACKING_URI', 'http://localhost:5000')
    
    # FastAPI
    FASTAPI_HOST = os.getenv('FASTAPI_HOST', '0.0.0.0')
    FASTAPI_PORT = int(os.getenv('FASTAPI_PORT', 8000))
    
    # Device
    DEVICE = os.getenv('DEVICE', 'cuda')
    
    @classmethod
    def ensure_directories(cls):
        """Create necessary directories"""
        os.makedirs(cls.DATA_PATH, exist_ok=True)
        os.makedirs(cls.MODELS_PATH, exist_ok=True)


# Plant disease classes
PLANT_CLASSES = {
    0: "Apple___Apple_scab",
    1: "Apple___Black_rot",
    2: "Apple___Cedar_apple_rust",
    3: "Apple___healthy",
    4: "Corn_(maize)___Cercospora_leaf_spot_Gray_leaf_spot",
    5: "Corn_(maize)___Common_rust_",
    6: "Corn_(maize)___Northern_Leaf_Blight",
    7: "Corn_(maize)___healthy",
    8: "Grape___Black_rot",
    9: "Grape___Esca_(Black_Measles)",
    10: "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)",
    11: "Grape___healthy",
    12: "Potato___Early_blight",
    13: "Potato___Late_blight",
    14: "Potato___healthy",
}

# Training hyperparameters for V2
V2_TRAINING_STAGES = [
    {
        'stage': 1,
        'epochs': 5,
        'unfreeze_blocks': 0,
        'learning_rate': 0.001,
        'description': 'Train head only (frozen backbone)'
    },
    {
        'stage': 2,
        'epochs': 5,
        'unfreeze_blocks': 2,
        'learning_rate': 0.0005,
        'description': 'Unfreeze last 2 blocks'
    },
    {
        'stage': 3,
        'epochs': 5,
        'unfreeze_blocks': 10,
        'learning_rate': 0.0001,
        'description': 'Unfreeze all blocks (fine-tuning)'
    },
]


if __name__ == "__main__":
    Config.ensure_directories()
    print("✅ Configuration initialized")
    print(f"  Data path: {Config.DATA_PATH}")
    print(f"  Models path: {Config.MODELS_PATH}")
    print(f"  Batch size: {Config.BATCH_SIZE}")
    print(f"  Learning rate: {Config.LEARNING_RATE}")
    print(f"  Epochs: {Config.EPOCHS}")
