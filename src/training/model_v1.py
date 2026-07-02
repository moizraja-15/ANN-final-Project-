"""Model V1: Custom CNN Architecture"""

import torch
import torch.nn as nn


class PlantDiseaseDetectorV1(nn.Module):
    """
    Custom CNN for plant disease detection.
    
    Architecture:
    - 4 convolutional blocks with BatchNorm and ReLU
    - MaxPooling after each block
    - Global Average Pooling
    - 2 fully connected layers with Dropout
    
    Target accuracy: ~85%
    Parameters: ~3.5M
    """
    
    def __init__(self, num_classes=15, dropout_rate=0.5):
        """
        Initialize Model V1
        
        Args:
            num_classes (int): Number of output classes (default: 15)
            dropout_rate (float): Dropout rate (default: 0.5)
        """
        super(PlantDiseaseDetectorV1, self).__init__()
        self.num_classes = num_classes
        
        # Block 1: 32 filters
        self.block1 = nn.Sequential(
            nn.Conv2d(3, 32, kernel_size=3, padding=1),
            nn.BatchNorm2d(32),
            nn.ReLU(inplace=True),
            nn.MaxPool2d(kernel_size=2, stride=2),
        )
        
        # Block 2: 64 filters
        self.block2 = nn.Sequential(
            nn.Conv2d(32, 64, kernel_size=3, padding=1),
            nn.BatchNorm2d(64),
            nn.ReLU(inplace=True),
            nn.MaxPool2d(kernel_size=2, stride=2),
        )
        
        # Block 3: 128 filters
        self.block3 = nn.Sequential(
            nn.Conv2d(64, 128, kernel_size=3, padding=1),
            nn.BatchNorm2d(128),
            nn.ReLU(inplace=True),
            nn.MaxPool2d(kernel_size=2, stride=2),
        )
        
        # Block 4: 256 filters
        self.block4 = nn.Sequential(
            nn.Conv2d(128, 256, kernel_size=3, padding=1),
            nn.BatchNorm2d(256),
            nn.ReLU(inplace=True),
        )
        
        # Global Average Pooling
        self.avgpool = nn.AdaptiveAvgPool2d((1, 1))
        
        # Classification head
        self.classifier = nn.Sequential(
            nn.Dropout(p=dropout_rate),
            nn.Linear(256, 256),
            nn.ReLU(inplace=True),
            nn.Dropout(p=dropout_rate),
            nn.Linear(256, num_classes),
        )
    
    def forward(self, x):
        """Forward pass"""
        # Convolutional blocks
        x = self.block1(x)
        x = self.block2(x)
        x = self.block3(x)
        x = self.block4(x)
        
        # Global pooling
        x = self.avgpool(x)
        x = torch.flatten(x, 1)
        
        # Classification
        x = self.classifier(x)
        
        return x
    
    def get_model_info(self):
        """Return model information"""
        total_params = sum(p.numel() for p in self.parameters())
        trainable_params = sum(p.numel() for p in self.parameters() if p.requires_grad)
        
        return {
            'name': 'PlantDiseaseDetectorV1',
            'total_parameters': total_params,
            'trainable_parameters': trainable_params,
            'architecture': 'Custom CNN (4 blocks)',
            'target_accuracy': '~85%',
            'input_shape': (3, 224, 224),
            'num_classes': self.num_classes,
        }


if __name__ == "__main__":
    # Test model
    model = PlantDiseaseDetectorV1(num_classes=15)
    
    # Print model info
    print("Model V1 Information:")
    info = model.get_model_info()
    for key, value in info.items():
        print(f"  {key}: {value}")
    
    # Test forward pass
    x = torch.randn(1, 3, 224, 224)
    output = model(x)
    print(f"\nInput shape: {x.shape}")
    print(f"Output shape: {output.shape}")
