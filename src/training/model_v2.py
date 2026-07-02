"""Model V2: Transfer Learning with EfficientNet-B0"""

import torch
import torch.nn as nn
import timm


class PlantDiseaseDetectorV2(nn.Module):
    """
    Transfer Learning model using EfficientNet-B0 backbone.
    
    Architecture:
    - EfficientNet-B0 backbone (pretrained on ImageNet)
    - Initially frozen backbone
    - Custom head: GlobalAvgPool → Dense → ReLU → Dropout → Dense
    - Progressive unfreezing during training
    
    Target accuracy: ~93%
    Parameters: ~7.2M
    """
    
    def __init__(self, num_classes=15, pretrained=True, dropout_rate=0.3):
        """
        Initialize Model V2
        
        Args:
            num_classes (int): Number of output classes (default: 15)
            pretrained (bool): Use pretrained ImageNet weights (default: True)
            dropout_rate (float): Dropout rate for head (default: 0.3)
        """
        super(PlantDiseaseDetectorV2, self).__init__()
        self.num_classes = num_classes
        
        # Load pretrained EfficientNet-B0
        self.backbone = timm.create_model(
            'efficientnet_b0',
            pretrained=pretrained,
            num_classes=0,  # Remove classification head
            in_chans=3,
        )
        
        # Get backbone output features
        backbone_output_features = self.backbone.num_features
        
        # Custom classification head
        self.head = nn.Sequential(
            nn.AdaptiveAvgPool2d((1, 1)),
            nn.Flatten(),
            nn.Dropout(p=dropout_rate),
            nn.Linear(backbone_output_features, 256),
            nn.ReLU(inplace=True),
            nn.Dropout(p=dropout_rate * 0.67),
            nn.Linear(256, num_classes),
        )
        
        # Initially freeze backbone
        self._freeze_backbone()
    
    def _freeze_backbone(self):
        """Freeze all backbone parameters"""
        for param in self.backbone.parameters():
            param.requires_grad = False
    
    def _unfreeze_backbone(self, num_blocks=2):
        """
        Progressive unfreezing: unfreeze last N blocks
        
        Args:
            num_blocks (int): Number of blocks to unfreeze from the end
        """
        # Get all named parameters from backbone
        backbone_params = list(self.backbone.named_parameters())
        
        # Unfreeze last N blocks
        for name, param in backbone_params[-num_blocks*10:]:  # Approximate blocks
            param.requires_grad = True
    
    def forward(self, x):
        """Forward pass"""
        # Backbone
        x = self.backbone(x)
        
        # Head
        x = self.head(x)
        
        return x
    
    def get_model_info(self):
        """Return model information"""
        total_params = sum(p.numel() for p in self.parameters())
        trainable_params = sum(p.numel() for p in self.parameters() if p.requires_grad)
        frozen_params = total_params - trainable_params
        
        return {
            'name': 'PlantDiseaseDetectorV2',
            'total_parameters': total_params,
            'trainable_parameters': trainable_params,
            'frozen_parameters': frozen_params,
            'backbone': 'EfficientNet-B0',
            'pretrained': True,
            'architecture': 'Transfer Learning',
            'target_accuracy': '~93%',
            'input_shape': (3, 224, 224),
            'num_classes': self.num_classes,
        }


if __name__ == "__main__":
    # Test model
    model = PlantDiseaseDetectorV2(num_classes=15)
    
    # Print model info
    print("Model V2 Information:")
    info = model.get_model_info()
    for key, value in info.items():
        print(f"  {key}: {value}")
    
    # Test forward pass
    x = torch.randn(1, 3, 224, 224)
    output = model(x)
    print(f"\nInput shape: {x.shape}")
    print(f"Output shape: {output.shape}")
    
    # Test progressive unfreezing
    print("\nProgressive Unfreezing:")
    model._unfreeze_backbone(num_blocks=2)
    info = model.get_model_info()
    print(f"  Trainable parameters: {info['trainable_parameters']}")
