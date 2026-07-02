"""Training script for Model V1 (Custom CNN)"""

import os
import sys
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, random_split
from torchvision import datasets, transforms
import mlflow
from pathlib import Path
from tqdm import tqdm

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from training.model_v1 import PlantDiseaseDetectorV1
from utils.config import Config


class TrainerV1:
    """Trainer for Model V1"""
    
    def __init__(self, config):
        self.config = config
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        self.model = None
        self.train_loader = None
        self.val_loader = None
        self.optimizer = None
        self.criterion = None
        
        print(f"Using device: {self.device}")
    
    def prepare_data(self):
        """Prepare datasets"""
        print("Preparing datasets...")
        
        # Data augmentation and normalization
        train_transforms = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.RandomHorizontalFlip(),
            transforms.RandomRotation(15),
            transforms.ColorJitter(brightness=0.2, contrast=0.2),
            transforms.ToTensor(),
            transforms.Normalize(
                mean=[0.485, 0.456, 0.406],
                std=[0.229, 0.224, 0.225]
            ),
        ])
        
        val_transforms = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize(
                mean=[0.485, 0.456, 0.406],
                std=[0.229, 0.224, 0.225]
            ),
        ])
        
        # Check if data exists
        data_path = self.config.DATA_PATH
        if not os.path.exists(data_path):
            print(f"⚠️  Data not found at {data_path}")
            print("Please run: python src/utils/download_dataset.py")
            sys.exit(1)
        
        # Load full dataset
        dataset = datasets.ImageFolder(
            root=data_path,
            transform=train_transforms
        )
        
        # Split into train and validation
        train_size = int(0.8 * len(dataset))
        val_size = len(dataset) - train_size
        train_dataset, val_dataset = random_split(
            dataset,
            [train_size, val_size]
        )
        
        # Update validation transforms
        val_dataset.dataset.transform = val_transforms
        
        # Create dataloaders
        self.train_loader = DataLoader(
            train_dataset,
            batch_size=self.config.BATCH_SIZE,
            shuffle=True,
            num_workers=4,
        )
        
        self.val_loader = DataLoader(
            val_dataset,
            batch_size=self.config.BATCH_SIZE,
            shuffle=False,
            num_workers=4,
        )
        
        print(f"  Train samples: {len(train_dataset)}")
        print(f"  Val samples: {len(val_dataset)}")
        print(f"  Classes: {len(dataset.classes)}")
    
    def build_model(self):
        """Build model"""
        print("Building model...")
        self.model = PlantDiseaseDetectorV1(
            num_classes=len(self.train_loader.dataset.dataset.classes),
            dropout_rate=self.config.DROPOUT_RATE
        ).to(self.device)
        
        # Print model info
        info = self.model.get_model_info()
        for key, value in info.items():
            print(f"  {key}: {value}")
    
    def setup_training(self):
        """Setup optimizer and loss"""
        self.criterion = nn.CrossEntropyLoss()
        self.optimizer = optim.Adam(
            self.model.parameters(),
            lr=self.config.LEARNING_RATE,
            weight_decay=1e-4,
        )
    
    def train_epoch(self, epoch):
        """Train one epoch"""
        self.model.train()
        total_loss = 0.0
        correct = 0
        total = 0
        
        pbar = tqdm(self.train_loader, desc=f"Epoch {epoch+1} [Train]")
        for batch_idx, (data, target) in enumerate(pbar):
            data, target = data.to(self.device), target.to(self.device)
            
            # Forward pass
            self.optimizer.zero_grad()
            output = self.model(data)
            loss = self.criterion(output, target)
            
            # Backward pass
            loss.backward()
            self.optimizer.step()
            
            # Statistics
            total_loss += loss.item()
            _, predicted = output.max(1)
            total += target.size(0)
            correct += predicted.eq(target).sum().item()
            
            pbar.set_postfix({
                'loss': total_loss / (batch_idx + 1),
                'acc': 100.0 * correct / total
            })
        
        avg_loss = total_loss / len(self.train_loader)
        accuracy = 100.0 * correct / total
        
        return avg_loss, accuracy
    
    def validate(self, epoch):
        """Validate on validation set"""
        self.model.eval()
        total_loss = 0.0
        correct = 0
        total = 0
        
        with torch.no_grad():
            pbar = tqdm(self.val_loader, desc=f"Epoch {epoch+1} [Val]")
            for batch_idx, (data, target) in enumerate(pbar):
                data, target = data.to(self.device), target.to(self.device)
                
                output = self.model(data)
                loss = self.criterion(output, target)
                
                total_loss += loss.item()
                _, predicted = output.max(1)
                total += target.size(0)
                correct += predicted.eq(target).sum().item()
                
                pbar.set_postfix({
                    'loss': total_loss / (batch_idx + 1),
                    'acc': 100.0 * correct / total
                })
        
        avg_loss = total_loss / len(self.val_loader)
        accuracy = 100.0 * correct / total
        
        return avg_loss, accuracy
    
    def train(self):
        """Full training loop"""
        print("\nStarting training with MLflow tracking...")
        
        # Start MLflow experiment
        mlflow.set_experiment("Plant_Disease_Detection")
        
        with mlflow.start_run(run_name="Model_V1_CustomCNN"):
            # Log hyperparameters
            mlflow.log_params({
                'model': 'PlantDiseaseDetectorV1',
                'batch_size': self.config.BATCH_SIZE,
                'learning_rate': self.config.LEARNING_RATE,
                'epochs': self.config.EPOCHS,
                'dropout_rate': self.config.DROPOUT_RATE,
                'device': str(self.device),
            })
            
            best_val_acc = 0.0
            best_model_path = 'models/model_v1_best.pth'
            
            for epoch in range(self.config.EPOCHS):
                # Train
                train_loss, train_acc = self.train_epoch(epoch)
                
                # Validate
                val_loss, val_acc = self.validate(epoch)
                
                # Log metrics
                mlflow.log_metrics({
                    'train_loss': train_loss,
                    'train_accuracy': train_acc,
                    'val_loss': val_loss,
                    'val_accuracy': val_acc,
                }, step=epoch)
                
                print(f"\nEpoch {epoch+1}/{self.config.EPOCHS}")
                print(f"  Train Loss: {train_loss:.4f}, Accuracy: {train_acc:.2f}%")
                print(f"  Val Loss: {val_loss:.4f}, Accuracy: {val_acc:.2f}%")
                
                # Save best model
                if val_acc > best_val_acc:
                    best_val_acc = val_acc
                    os.makedirs(os.path.dirname(best_model_path), exist_ok=True)
                    torch.save(self.model.state_dict(), best_model_path)
                    print(f"  ✅ Best model saved (Val Acc: {val_acc:.2f}%)")
            
            # Log final metrics
            mlflow.log_metric('best_val_accuracy', best_val_acc)
            
            # Log model
            mlflow.pytorch.log_model(
                self.model,
                "model",
                registered_model_name="PlantDiseaseDetectorV1"
            )
            
            print(f"\n✅ Training complete!")
            print(f"  Best validation accuracy: {best_val_acc:.2f}%")
            print(f"  Model saved to: {best_model_path}")


def main():
    """Main training function"""
    config = Config()
    
    trainer = TrainerV1(config)
    trainer.prepare_data()
    trainer.build_model()
    trainer.setup_training()
    trainer.train()


if __name__ == "__main__":
    main()
