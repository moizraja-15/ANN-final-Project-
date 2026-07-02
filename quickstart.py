"""
Quick start script for Plant Disease Detection project
"""

import os
import sys
import subprocess
from pathlib import Path

PROJECT_DIR = Path("c:/Users/Minicabees/Downloads/pdd-project")
VENV_DIR = PROJECT_DIR / "venv"


def run_command(cmd, cwd=PROJECT_DIR):
    """Run a command"""
    try:
        result = subprocess.run(
            cmd,
            cwd=str(cwd),
            shell=True,
            capture_output=True,
            text=True
        )
        return result.returncode, result.stdout, result.stderr
    except Exception as e:
        return 1, "", str(e)


def print_section(title):
    """Print section header"""
    print(f"\n{'='*70}")
    print(f"  {title}")
    print('='*70)


def main():
    """Main function"""
    print_section("🌿 Plant Disease Detection - Quick Start")
    
    os.chdir(PROJECT_DIR)
    
    # Step 1: Create virtual environment
    print_section("Step 1: Creating Python Virtual Environment")
    if VENV_DIR.exists():
        print("✅ Virtual environment already exists")
    else:
        print("Creating venv...")
        code, out, err = run_command("python -m venv venv")
        if code == 0:
            print("✅ Virtual environment created")
        else:
            print(f"❌ Failed to create venv: {err}")
            return
    
    # Determine activate script path
    if sys.platform == "win32":
        activate_script = VENV_DIR / "Scripts" / "activate.bat"
        pip_cmd = str(VENV_DIR / "Scripts" / "pip.exe")
    else:
        activate_script = VENV_DIR / "bin" / "activate"
        pip_cmd = str(VENV_DIR / "bin" / "pip")
    
    # Step 2: Install dependencies
    print_section("Step 2: Installing Dependencies")
    print("Installing packages from requirements.txt...")
    code, out, err = run_command(f"{pip_cmd} install -r requirements.txt")
    if code == 0:
        print("✅ Dependencies installed successfully")
    else:
        print(f"⚠️  Some packages may have failed: {err[:200]}")
    
    # Step 3: Create directories
    print_section("Step 3: Creating Required Directories")
    dirs = ["models", "data", "logs"]
    for d in dirs:
        os.makedirs(PROJECT_DIR / d, exist_ok=True)
        print(f"✅ Created/verified: {d}/")
    
    # Step 4: Initialize git
    print_section("Step 4: Initialize Git Repository")
    print("Run this command to initialize git and make commits:")
    print(f"\n  cd {PROJECT_DIR}")
    print(f"  python init_git.py")
    
    # Step 5: Test imports
    print_section("Step 5: Testing Python Imports")
    test_code = """
import torch
import fastapi
import mlflow
print("✅ PyTorch:", torch.__version__)
print("✅ FastAPI:", fastapi.__version__)
print("✅ MLflow:", mlflow.__version__)
"""
    
    code, out, err = run_command(f"python -c \"{test_code}\"")
    if code == 0:
        print(out)
    else:
        print(f"⚠️  Some imports failed (may need reactivation)")
    
    # Step 6: Show next steps
    print_section("Next Steps")
    print("""
1. Activate virtual environment:
   - Windows: venv\\Scripts\\activate
   - Linux/Mac: source venv/bin/activate

2. Download dataset:
   python src/utils/download_dataset.py

3. Train Model V1:
   python src/training/train_v1.py

4. Train Model V2:
   python src/training/train_v2.py

5. View MLflow results:
   mlflow ui
   # Open http://localhost:5000

6. Run FastAPI server:
   python -m uvicorn src.api.main:app --reload

7. Initialize Git and push:
   python init_git.py

8. Deploy with Docker:
   docker build -t pdd-api:latest .
   docker run -p 8000:8000 pdd-api:latest

9. Deploy with Kubernetes:
   kubectl apply -f k8s/deployment.yaml
""")
    
    # Step 7: Configuration
    print_section("Configuration")
    print(f"Project directory: {PROJECT_DIR}")
    print(f"Virtual environment: {VENV_DIR}")
    print(f"Python: {sys.executable}")
    print(f"Platform: {sys.platform}")
    
    # Show commands for activation
    print_section("Quick Commands")
    if sys.platform == "win32":
        print(f"  venv\\Scripts\\activate")
    else:
        print(f"  source venv/bin/activate")
    
    print(f"  python -m uvicorn src.api.main:app --reload")
    print(f"  mlflow ui")
    print(f"  python init_git.py")
    
    print("\n✅ Setup complete! Follow the next steps above.\n")


if __name__ == "__main__":
    main()
