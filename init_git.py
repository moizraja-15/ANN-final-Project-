#!/usr/bin/env python3
"""
Initialize Git repository and make commits for the Plant Disease Detection project
"""

import os
import subprocess
from pathlib import Path
from typing import List, Tuple

PROJECT_DIR = Path("c:/Users/Minicabees/Downloads/pdd-project")

COMMITS = [
    ("Step 1: Project setup - Initial structure and configuration",
     ["README.md", "requirements.txt", ".gitignore", ".env.example", "LICENSE"]),
    
    ("Step 2: Model architectures - Custom CNN V1 and EfficientNet-B0 V2",
     ["src/training/model_v1.py", "src/training/model_v2.py", "src/training/__init__.py"]),
    
    ("Step 3: Training utilities - Config, dataset download, and inference tools",
     ["src/utils/config.py", "src/utils/download_dataset.py", "src/utils/inference.py", "src/utils/__init__.py"]),
    
    ("Step 4: Training scripts - V1 and V2 with MLflow integration",
     ["src/training/train_v1.py", "src/training/train_v2.py"]),
    
    ("Step 5: FastAPI serving - Prediction endpoints and model serving",
     ["src/api/main.py", "src/api/__init__.py", "src/__init__.py"]),
    
    ("Step 6: Docker containerization - Multi-stage build and docker-compose",
     ["Dockerfile", "docker-compose.yml"]),
    
    ("Step 7: Kubernetes orchestration - Deployment with HPA and health checks",
     ["k8s/deployment.yaml"]),
    
    ("Step 8: GitHub Actions CI/CD - Automated testing and building",
     [".github/workflows/ci.yml"]),
    
    ("Step 9: Unit tests - Model and inference tests",
     ["tests/"]),
]


def run_git_command(cmd: List[str], cwd: Path = PROJECT_DIR) -> Tuple[int, str, str]:
    """Run git command"""
    try:
        result = subprocess.run(
            cmd,
            cwd=str(cwd),
            capture_output=True,
            text=True,
            check=False
        )
        return result.returncode, result.stdout, result.stderr
    except Exception as e:
        print(f"Error running command {' '.join(cmd)}: {e}")
        return 1, "", str(e)


def init_git():
    """Initialize git repository"""
    print("🔧 Initializing Git repository...")
    
    # Check if .git already exists
    git_dir = PROJECT_DIR / ".git"
    if git_dir.exists():
        print("⚠️  Git repository already exists")
    else:
        code, out, err = run_git_command(["git", "init"])
        if code == 0:
            print("✅ Git repository initialized")
        else:
            print(f"❌ Failed to initialize git: {err}")
            return False
    
    # Configure git
    print("📝 Configuring Git...")
    run_git_command(["git", "config", "user.name", "Developer"])
    run_git_command(["git", "config", "user.email", "dev@example.com"])
    print("✅ Git configured")
    
    return True


def make_commits():
    """Make commits for each step"""
    print("\n📦 Making commits...")
    
    for i, (message, files) in enumerate(COMMITS, 1):
        print(f"\n  [{i}/{len(COMMITS)}] {message}")
        
        # Stage files
        for file in files:
            code, _, err = run_git_command(["git", "add", file])
            if code != 0:
                print(f"      ⚠️  Warning staging {file}: {err}")
        
        # Commit
        code, out, err = run_git_command(["git", "commit", "-m", message])
        if code == 0:
            print(f"      ✅ Committed")
        else:
            if "nothing to commit" in err:
                print(f"      ℹ️  No changes to commit")
            else:
                print(f"      ❌ Failed: {err}")
    
    print("\n✅ All commits created")


def add_remote_and_push():
    """Add remote and push to GitHub"""
    print("\n🚀 Adding remote and pushing to GitHub...")
    
    # Check if remote exists
    code, out, _ = run_git_command(["git", "remote", "-v"])
    if "origin" in out:
        print("  Removing existing remote...")
        run_git_command(["git", "remote", "remove", "origin"])
    
    # Add remote
    repo_url = "https://github.com/moizraja-15/ANN-final-Project-.git"
    code, _, err = run_git_command(["git", "remote", "add", "origin", repo_url])
    if code == 0:
        print(f"✅ Remote added: {repo_url}")
    else:
        print(f"❌ Failed to add remote: {err}")
        return False
    
    # Rename branch to main
    code, _, err = run_git_command(["git", "branch", "-M", "main"])
    if code == 0:
        print("✅ Branch renamed to main")
    else:
        print(f"⚠️  Could not rename branch: {err}")
    
    # Push
    print("\n  Pushing to GitHub (this may take a moment)...")
    code, out, err = run_git_command(["git", "push", "-u", "origin", "main"])
    if code == 0:
        print("✅ Successfully pushed to GitHub!")
        print(f"\n🎉 Repository URL: {repo_url}")
        return True
    else:
        if "Could not resolve host" in err or "fatal: destination path" in err:
            print(f"⚠️  Network error: {err}")
            print("\nℹ️  You can push manually later using:")
            print(f"    cd {PROJECT_DIR}")
            print("    git push -u origin main")
        else:
            print(f"❌ Failed to push: {err}")
        return False


def main():
    """Main function"""
    print("=" * 70)
    print("🌿 Plant Disease Detection - Git Repository Setup")
    print("=" * 70)
    
    # Change to project directory
    os.chdir(PROJECT_DIR)
    
    # Initialize git
    if not init_git():
        return
    
    # Make commits
    make_commits()
    
    # Add remote and push
    try:
        add_remote_and_push()
    except Exception as e:
        print(f"\n⚠️  Could not push automatically: {e}")
        print("\nTo push manually, run:")
        print(f"  cd {PROJECT_DIR}")
        print("  git push -u origin main")
    
    print("\n" + "=" * 70)
    print("✅ Setup complete!")
    print("=" * 70)
    print(f"\nProject directory: {PROJECT_DIR}")
    print(f"Repository: https://github.com/moizraja-15/ANN-final-Project-")
    print("\nNext steps:")
    print("1. Set up Python environment: python -m venv venv")
    print("2. Activate environment: source venv/bin/activate (or venv\\Scripts\\activate on Windows)")
    print("3. Install dependencies: pip install -r requirements.txt")
    print("4. Download dataset: python src/utils/download_dataset.py")
    print("5. Train models: python src/training/train_v1.py")
    print("6. View MLflow: mlflow ui (then open http://localhost:5000)")
    print("7. Run API: python -m uvicorn src.api.main:app --reload")


if __name__ == "__main__":
    main()
