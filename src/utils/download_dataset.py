"""Download PlantVillage dataset from Kaggle"""

import os
import sys
from pathlib import Path
from kaggle.api.kaggle_api_extended import KaggleApi

# Setup Kaggle API credentials path
KAGGLE_CONFIG = Path.home() / '.kaggle' / 'kaggle.json'

def download_dataset(dataset_name='emmarex/plantdisease', output_path='data'):
    """
    Download PlantVillage dataset from Kaggle
    
    Args:
        dataset_name (str): Kaggle dataset identifier
        output_path (str): Directory to save dataset
    """
    
    print(f"Downloading dataset: {dataset_name}")
    print(f"Output path: {output_path}")
    
    # Create output directory
    os.makedirs(output_path, exist_ok=True)
    
    # Check if Kaggle credentials exist
    if not KAGGLE_CONFIG.exists():
        print("⚠️  Kaggle credentials not found!")
        print(f"Please place your kaggle.json at: {KAGGLE_CONFIG}")
        print("\nTo get Kaggle API credentials:")
        print("1. Go to https://www.kaggle.com/settings/account")
        print("2. Click 'Create New API Token'")
        print("3. Save kaggle.json to ~/.kaggle/")
        sys.exit(1)
    
    try:
        # Initialize API
        api = KaggleApi()
        api.authenticate()
        
        # Download dataset
        print(f"Downloading {dataset_name}...")
        api.dataset_download_files(dataset_name, path=output_path, unzip=True)
        
        print("✅ Dataset download complete!")
        print(f"Dataset saved to: {output_path}")
        
        # List downloaded files
        if os.path.exists(output_path):
            files = os.listdir(output_path)
            print(f"\nDownloaded files ({len(files)}):")
            for f in files[:10]:  # Show first 10
                print(f"  - {f}")
            if len(files) > 10:
                print(f"  ... and {len(files) - 10} more files")
                
    except Exception as e:
        print(f"❌ Error downloading dataset: {e}")
        sys.exit(1)

if __name__ == "__main__":
    download_dataset()
