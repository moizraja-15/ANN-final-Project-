# 🌿 Plant Disease Detection - Advanced ML Project

> An end-to-end machine learning system for detecting plant diseases using Custom CNN and Transfer Learning with EfficientNet-B0, served via FastAPI, containerized with Docker, and deployed with Kubernetes.

## 📋 Project Overview

This project demonstrates a complete ML pipeline from data preparation to production deployment:

- **Step 1**: Environment setup with Python, PyTorch, MLflow, and FastAPI
- **Step 2**: Dataset preparation using PlantVillage dataset (87,000 images)
- **Step 3**: Model V1 - Custom CNN (target ~85% accuracy)
- **Step 4**: Model V2 - Transfer Learning with EfficientNet-B0 (target ~93% accuracy)
- **Step 5**: MLflow experiment tracking and model registry
- **Step 6**: FastAPI production serving with automatic docs
- **Step 7**: Docker containerization with health checks
- **Step 8**: GitHub repository with clean commit history
- **Step 9**: CI/CD pipeline with GitHub Actions
- **Step 10**: Kubernetes deployment with Minikube

## 🎯 Key Features

| Feature | Details |
|---------|---------|
| **Dataset** | PlantVillage - 15 classes, 87,000 images |
| **Model V1** | Custom CNN - 4 conv blocks, BatchNorm, GAP |
| **Model V2** | EfficientNet-B0 transfer learning with progressive unfreezing |
| **API** | FastAPI with Swagger UI documentation |
| **Monitoring** | MLflow tracking with experiment comparison |
| **Deployment** | Docker, Kubernetes, CI/CD ready |

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- Docker (for containerization)
- Kubernetes/Minikube (for orchestration)
- Git

### Installation

```bash
# Clone repository
git clone https://github.com/moizraja-15/ANN-final-Project-.git
cd ANN-final-Project-

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Download dataset
python src/utils/download_dataset.py

# Train Model V1
python src/training/train_v1.py

# Train Model V2
python src/training/train_v2.py

# View MLflow results
mlflow ui

# Run FastAPI server
uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000
```

Visit http://localhost:8000/docs for interactive API documentation.

## 📊 Model Architecture

### Model V1: Custom CNN
```
Input (224x224x3)
  ↓
Conv2D(32) → BatchNorm → ReLU → MaxPool
  ↓
Conv2D(64) → BatchNorm → ReLU → MaxPool
  ↓
Conv2D(128) → BatchNorm → ReLU → MaxPool
  ↓
Conv2D(256) → BatchNorm → ReLU → GlobalAvgPool
  ↓
Dropout(0.5) → Dense(256) → ReLU → Dense(15)
  ↓
Output (15 classes)
```

### Model V2: EfficientNet-B0 Transfer Learning
```
Input (224x224x3)
  ↓
EfficientNet-B0 Backbone (Frozen initially)
  ↓
GlobalAvgPool → Dropout(0.3) → Dense(256) → ReLU
  ↓
Dropout(0.2) → Dense(15)
  ↓
Output (15 classes)
```

## 🐳 Docker Usage

```bash
# Build image
docker build -t pdd-api:latest .

# Run container
docker run -p 8000:8000 pdd-api:latest

# Check health
curl http://localhost:8000/health
```

## ☸️ Kubernetes Deployment

```bash
# Apply manifests
kubectl apply -f k8s/

# Check pods
kubectl get pods

# Port forward
kubectl port-forward svc/pdd-api 8000:8000

# Access API
curl http://localhost:8000/predict
```

## 📁 Project Structure

```
pdd-project/
├── src/
│   ├── training/          # Model training scripts
│   │   ├── train_v1.py    # Custom CNN training
│   │   └── train_v2.py    # Transfer learning training
│   ├── api/               # FastAPI application
│   │   ├── main.py        # API endpoints
│   │   └── utils.py       # Helper functions
│   └── utils/             # Utility functions
│       └── download_dataset.py
├── models/                # Saved models
├── data/                  # Dataset directory
├── k8s/                   # Kubernetes manifests
├── .github/workflows/     # GitHub Actions CI/CD
├── Dockerfile             # Container configuration
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## 📈 MLflow Tracking

All experiments are tracked in MLflow. To view results:

```bash
mlflow ui
```

Access at http://localhost:5000 to:
- Compare Model V1 vs V2
- View metrics, parameters, and artifacts
- Register best model to model registry

## 🔄 API Endpoints

### Health Check
```bash
GET /health
```

### Root
```bash
GET /
```

### Prediction
```bash
POST /predict
Content-Type: multipart/form-data

{
  "file": <binary_image>
}

Response:
{
  "class": "Tomato_Early_blight",
  "confidence": 0.94,
  "model_version": "v2"
}
```

## 📊 Performance

| Metric | Model V1 | Model V2 |
|--------|----------|----------|
| Accuracy | ~85% | ~93% |
| Parameters | ~3.5M | ~7.2M |
| Training Time | ~2 hours | ~1.5 hours |
| Inference Time | ~50ms | ~45ms |

## 🔧 Configuration

Environment variables:

```env
MODEL_PATH=models/efficientnet_v2.pth
MLFLOW_TRACKING_URI=http://localhost:5000
FASTAPI_HOST=0.0.0.0
FASTAPI_PORT=8000
BATCH_SIZE=32
LEARNING_RATE=0.001
```

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Authors

- Moiz Raja

## 🙏 Acknowledgments

- PlantVillage dataset creators
- PyTorch and TensorFlow communities
- FastAPI framework
- MLflow team

---

**Questions?** Open an issue or contact the team. Happy farming! 🌾
