#!/bin/bash

# Git initialization and commit script

cd /c/Users/Minicabees/Downloads/pdd-project

# Initialize git repository
git init
git config user.name "Developer"
git config user.email "dev@example.com"

# Commit 1: Initial project structure and configuration
git add README.md requirements.txt .gitignore .env.example LICENSE
git commit -m "Step 1: Project setup - Initial structure and configuration"

# Commit 2: Model architectures
git add src/training/model_v1.py src/training/model_v2.py src/training/__init__.py
git commit -m "Step 2: Model architectures - Custom CNN V1 and EfficientNet-B0 V2"

# Commit 3: Training utilities and configuration
git add src/utils/config.py src/utils/download_dataset.py src/utils/inference.py src/utils/__init__.py
git commit -m "Step 3: Training utilities - Config, dataset download, and inference tools"

# Commit 4: Training scripts
git add src/training/train_v1.py src/training/train_v2.py
git commit -m "Step 4: Training scripts - V1 and V2 with MLflow integration"

# Commit 5: FastAPI application
git add src/api/main.py src/api/__init__.py src/__init__.py
git commit -m "Step 5: FastAPI serving - Prediction endpoints and model serving"

# Commit 6: Docker configuration
git add Dockerfile docker-compose.yml
git commit -m "Step 6: Docker containerization - Multi-stage build and docker-compose"

# Commit 7: Kubernetes manifests
git add k8s/deployment.yaml
git commit -m "Step 7: Kubernetes orchestration - Deployment with HPA and health checks"

# Commit 8: CI/CD pipeline
git add .github/workflows/ci.yml
git commit -m "Step 8: GitHub Actions CI/CD - Automated testing and building"

# Commit 9: Tests
git add tests/
git commit -m "Step 9: Unit tests - Model and inference tests"

# Add remote and push
git remote add origin https://github.com/moizraja-15/ANN-final-Project-.git
git branch -M main
git push -u origin main

echo "✅ All commits pushed successfully!"
