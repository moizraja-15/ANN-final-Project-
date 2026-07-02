# 🚀 GETTING STARTED - Run Your Project Now!

## 📍 Your Project Location
```
c:\Users\Minicabees\Downloads\pdd-project
```

## ⚡ Quick Start (Choose One Path)

### Path 1: Automated Setup (Recommended) ⭐

```bash
cd c:\Users\Minicabees\Downloads\pdd-project
python quickstart.py
```

This will:
1. ✅ Create virtual environment
2. ✅ Install all dependencies
3. ✅ Create necessary directories
4. ✅ Test Python imports

**Time**: ~5-10 minutes

---

### Path 2: Manual Setup

```bash
# Navigate to project
cd c:\Users\Minicabees\Downloads\pdd-project

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

**Time**: ~5-15 minutes

---

## 🎯 Immediate Next Steps

### Step 1: Verify Installation (1 minute)

```bash
# Test Model V1
python -c "from src.training.model_v1 import PlantDiseaseDetectorV1; m = PlantDiseaseDetectorV1(); print('✅ Model V1 works')"

# Test Model V2
python -c "from src.training.model_v2 import PlantDiseaseDetectorV2; m = PlantDiseaseDetectorV2(pretrained=False); print('✅ Model V2 works')"

# Test API
python -c "from src.api.main import app; print('✅ FastAPI works')"
```

### Step 2: Run the FastAPI Server (3 minutes)

```bash
python -m uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000
```

**Expected Output**:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete
```

**Test in browser or curl**:
```bash
# Browser: Open http://localhost:8000/docs

# Or use curl:
curl http://localhost:8000/health
# Response: {"status":"healthy","model_loaded":false,"device":"cpu"}
```

### Step 3: Test the API (2 minutes)

**Via Swagger UI**:
- Open http://localhost:8000/docs
- Click on "POST /predict"
- Click "Try it out"
- Upload an image
- Click "Execute"

**Via curl** (if you have an image):
```bash
curl -X POST "http://localhost:8000/predict" \
  -F "file=@/path/to/plant_image.jpg"
```

**Expected Response**:
```json
{
  "success": true,
  "class": "Tomato_Early_blight",
  "confidence": 0.94,
  "is_healthy": false,
  "model_version": "v2",
  "class_index": 0
}
```

---

## 📊 Full Workflow (30 minutes)

### Complete Training & Deployment

```bash
# 1. Activate environment
source venv/bin/activate  # or venv\Scripts\activate on Windows

# 2. Download dataset (OPTIONAL - if you have Kaggle API)
python src/utils/download_dataset.py

# 3. Train Model V1 (15 minutes if dataset downloaded)
python src/training/train_v1.py

# 4. Train Model V2 (15 minutes if dataset downloaded)
python src/training/train_v2.py

# 5. View results in new terminal
mlflow ui
# Open http://localhost:5000

# 6. Run API in another terminal
python -m uvicorn src.api.main:app --reload

# 7. Test API
# Open http://localhost:8000/docs and upload an image
```

**Note**: If you don't have the dataset yet, API will still work but won't have trained models.

---

## 🐳 Docker Quick Start (5 minutes)

```bash
# Build Docker image
docker build -t pdd-api:latest .

# Run container
docker run -p 8000:8000 pdd-api:latest

# Test
curl http://localhost:8000/health

# Or use Docker Compose (includes MLflow)
docker-compose up -d
# API: http://localhost:8000
# MLflow: http://localhost:5000
```

---

## 🌐 Git & GitHub Push (5 minutes)

```bash
cd c:\Users\Minicabees\Downloads\pdd-project

# Initialize git and make commits
python init_git.py

# Verify on GitHub
# Visit: https://github.com/moizraja-15/ANN-final-Project-
```

---

## 📋 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'torch'"

**Solution**:
```bash
# Ensure venv is activated
source venv/bin/activate  # or venv\Scripts\activate

# Reinstall dependencies
pip install -r requirements.txt
```

### Issue: "No module named 'kaggle'"

**Solution**:
```bash
pip install kaggle

# Setup Kaggle credentials
# 1. Go to https://www.kaggle.com/settings/account
# 2. Click "Create New API Token"
# 3. Save kaggle.json to ~/.kaggle/
```

### Issue: "Port 8000 already in use"

**Solution**:
```bash
# Use a different port
python -m uvicorn src.api.main:app --reload --port 8001

# Or kill the process using port 8000
# Windows: netstat -ano | findstr :8000
# Linux: lsof -i :8000 | kill -9 <PID>
```

### Issue: "Docker build fails"

**Solution**:
```bash
# Clean up
docker system prune -a

# Rebuild with no cache
docker build --no-cache -t pdd-api:latest .
```

---

## 🎯 Common Commands Reference

### Python Environment
```bash
# Activate
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Deactivate
deactivate

# List installed packages
pip list

# Install new package
pip install package_name
```

### Training
```bash
# Train Model V1
python src/training/train_v1.py

# Train Model V2
python src/training/train_v2.py

# View MLflow experiments
mlflow ui  # http://localhost:5000
```

### API
```bash
# Run API
python -m uvicorn src.api.main:app --reload

# Run with specific port
python -m uvicorn src.api.main:app --reload --port 8001

# Run in background
python -m uvicorn src.api.main:app --host 0.0.0.0 --port 8000 > api.log 2>&1 &
```

### Testing
```bash
# Run all tests
pytest tests/ -v

# Run specific test
pytest tests/test_models.py::TestModelV1 -v

# Run with coverage
pytest tests/ --cov=src --cov-report=html
```

### Docker
```bash
# Build
docker build -t pdd-api:latest .

# Run
docker run -p 8000:8000 pdd-api:latest

# Run interactively
docker run -it -p 8000:8000 pdd-api:latest bash

# View logs
docker logs <container_id>

# Docker Compose
docker-compose up -d      # Start
docker-compose logs -f    # View logs
docker-compose down       # Stop
```

### Git
```bash
# Initialize and push
python init_git.py

# View commits
git log --oneline

# Check status
git status

# View diff
git diff

# Push manually
git push -u origin main
```

---

## ✨ What's Already Included

### Code Files (30+)
- ✅ 2 model architectures
- ✅ 2 complete training scripts
- ✅ FastAPI application with 6 endpoints
- ✅ MLflow integration
- ✅ Docker & Kubernetes configs
- ✅ CI/CD pipeline
- ✅ Unit tests

### Documentation (7 files)
- ✅ README.md - Overview
- ✅ SETUP.md - Detailed setup guide
- ✅ IMPLEMENTATION_COMPLETE.md - Full implementation details
- ✅ PROJECT_SUMMARY.md - Summary of what's built
- ✅ LICENSE - MIT License
- ✅ .env.example - Configuration template
- ✅ This file - Getting started guide

### Automation Scripts
- ✅ quickstart.py - One-command setup
- ✅ init_git.py - Git initialization with commits

---

## 📚 Documentation Files

| File | Purpose |
|------|---------|
| **README.md** | Project overview and features |
| **SETUP.md** | Complete setup guide (35KB) |
| **IMPLEMENTATION_COMPLETE.md** | Full 10-step implementation details |
| **PROJECT_SUMMARY.md** | What was built and checklist |
| **GETTING_STARTED.md** | This file - Quick start |

---

## 🔗 Important URLs

When services are running:

| Service | URL |
|---------|-----|
| FastAPI Docs | http://localhost:8000/docs |
| FastAPI Health | http://localhost:8000/health |
| MLflow UI | http://localhost:5000 |
| PostgreSQL | localhost:5432 |

---

## 📞 Need Help?

### Check These First
1. **Quick setup issues**: See "Troubleshooting" section above
2. **Setup details**: Read `SETUP.md`
3. **Implementation details**: Read `IMPLEMENTATION_COMPLETE.md`
4. **Project overview**: Read `README.md`
5. **Dataset issues**: Run `python src/utils/download_dataset.py`

### Common Fixes
```bash
# Reinstall everything fresh
pip install -r requirements.txt --force-reinstall

# Clear cache
pip cache purge

# Update pip
python -m pip install --upgrade pip

# Check Python version
python --version  # Should be 3.10+
```

---

## 🎉 You're Ready!

Your Plant Disease Detection project is **100% ready to run**.

**Recommended first step**:
```bash
cd c:\Users\Minicabees\Downloads\pdd-project
python quickstart.py
```

This will:
- Set up virtual environment
- Install dependencies
- Create directories
- Show you what to do next

**Then start the API**:
```bash
python -m uvicorn src.api.main:app --reload
```

**Finally test it**:
- Open http://localhost:8000/docs
- Try uploading a plant image

---

## 📊 Project Summary

| Component | Status | Location |
|-----------|--------|----------|
| Models | ✅ Ready | `src/training/` |
| Training | ✅ Ready | `src/training/train_*.py` |
| API | ✅ Ready | `src/api/main.py` |
| MLflow | ✅ Ready | Integrated in training scripts |
| Docker | ✅ Ready | `Dockerfile`, `docker-compose.yml` |
| Kubernetes | ✅ Ready | `k8s/deployment.yaml` |
| CI/CD | ✅ Ready | `.github/workflows/ci.yml` |
| Tests | ✅ Ready | `tests/` |
| Docs | ✅ Ready | `*.md` files |

---

## 🚀 Next 24 Hours

1. ✅ Run quickstart.py (5 min)
2. ✅ Verify API works (5 min)
3. ✅ Download dataset (30 min if slow internet)
4. ✅ Train models (2-3 hours)
5. ✅ View results in MLflow
6. ✅ Push to GitHub with commits
7. ✅ Deploy with Docker

---

**Happy coding! 🌾**

Questions? Check the documentation files or GitHub.

---

Generated: July 2, 2026
Location: `c:\Users\Minicabees\Downloads\pdd-project`
Repository: https://github.com/moizraja-15/ANN-final-Project-
