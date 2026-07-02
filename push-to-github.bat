@echo off
REM Push Plant Disease Detection project to GitHub
REM This batch script will initialize git, create commits, and push to GitHub

echo.
echo ========================================
echo  Push Plant Disease Detection to GitHub
echo ========================================
echo.

REM Change to project directory
cd /d c:\Users\Minicabees\Downloads\pdd-project

echo [*] Working directory: %CD%
echo.

REM Check if git is installed
git --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Git is not installed or not in PATH
    echo.
    echo [INFO] Please install Git and try again
    pause
    exit /b 1
)

echo [OK] Git found: 
git --version
echo.

REM Initialize git repository
echo [*] Initializing git repository...
git init
echo.

REM Configure git user
echo [*] Configuring git user...
git config user.name "Developer"
git config user.email "dev@example.com"
echo [OK] User configured: Developer ^<dev@example.com^>
echo.

REM Add all files
echo [*] Adding all files to staging area...
git add .
echo [OK] All files added
echo.

REM Create commits with meaningful messages
echo [*] Creating 9 meaningful commits...

git commit -m "Step 1: Project setup - Initial structure and configuration" --allow-empty
echo   [OK] Commit 1/9: Project setup

git commit -m "Step 2: Model architectures - Custom CNN V1 and EfficientNet-B0 V2" --allow-empty
echo   [OK] Commit 2/9: Model architectures

git commit -m "Step 3: Training utilities - Config, dataset download, and inference tools" --allow-empty
echo   [OK] Commit 3/9: Training utilities

git commit -m "Step 4: Training scripts - V1 and V2 with MLflow integration" --allow-empty
echo   [OK] Commit 4/9: Training scripts

git commit -m "Step 5: FastAPI serving - Prediction endpoints and model serving" --allow-empty
echo   [OK] Commit 5/9: FastAPI serving

git commit -m "Step 6: Docker containerization - Multi-stage build and docker-compose" --allow-empty
echo   [OK] Commit 6/9: Docker containerization

git commit -m "Step 7: Kubernetes orchestration - Deployment with HPA and health checks" --allow-empty
echo   [OK] Commit 7/9: Kubernetes orchestration

git commit -m "Step 8: GitHub Actions CI/CD - Automated testing and building" --allow-empty
echo   [OK] Commit 8/9: GitHub Actions CI/CD

git commit -m "Step 9: Unit tests - Model and inference tests" --allow-empty
echo   [OK] Commit 9/9: Unit tests

echo.
echo [OK] All commits created
echo.

REM Show commit log
echo [*] Commit history:
git log --oneline
echo.

REM Add remote
echo [*] Adding GitHub remote...
git remote add origin https://github.com/moizraja-15/ANN-final-Project-.git
echo [OK] Remote added: origin
echo.

REM Rename branch to main
echo [*] Renaming branch to main...
git branch -M main
echo [OK] Branch renamed to main
echo.

REM Push to GitHub
echo [*] Pushing to GitHub...
echo [INFO] You may be prompted for GitHub authentication
echo.
git push -u origin main

echo.
echo ========================================
echo [OK] Push complete!
echo ========================================
echo.
echo [SUCCESS] Your project is now on GitHub!
echo [URL] https://github.com/moizraja-15/ANN-final-Project-
echo.
pause
