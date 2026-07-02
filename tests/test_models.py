"""Unit tests for models"""

import torch
import pytest
from src.training.model_v1 import PlantDiseaseDetectorV1
from src.training.model_v2 import PlantDiseaseDetectorV2


class TestModelV1:
    """Test Model V1"""
    
    def test_model_initialization(self):
        """Test model initialization"""
        model = PlantDiseaseDetectorV1(num_classes=15)
        assert model is not None
        assert model.num_classes == 15
    
    def test_forward_pass(self):
        """Test forward pass"""
        model = PlantDiseaseDetectorV1(num_classes=15)
        x = torch.randn(1, 3, 224, 224)
        output = model(x)
        assert output.shape == (1, 15)
    
    def test_model_info(self):
        """Test model info"""
        model = PlantDiseaseDetectorV1(num_classes=15)
        info = model.get_model_info()
        assert 'name' in info
        assert 'total_parameters' in info
        assert info['num_classes'] == 15


class TestModelV2:
    """Test Model V2"""
    
    def test_model_initialization(self):
        """Test model initialization"""
        model = PlantDiseaseDetectorV2(num_classes=15, pretrained=False)
        assert model is not None
        assert model.num_classes == 15
    
    def test_forward_pass(self):
        """Test forward pass"""
        model = PlantDiseaseDetectorV2(num_classes=15, pretrained=False)
        x = torch.randn(1, 3, 224, 224)
        output = model(x)
        assert output.shape == (1, 15)
    
    def test_backbone_freezing(self):
        """Test backbone freezing"""
        model = PlantDiseaseDetectorV2(num_classes=15, pretrained=False)
        
        # Check initial state
        backbone_params = list(model.backbone.parameters())
        assert not all(p.requires_grad for p in backbone_params)
        
        # Unfreeze
        model._unfreeze_backbone(num_blocks=2)
        
        # Check unfrozen state
        info = model.get_model_info()
        assert info['trainable_parameters'] > 0
    
    def test_model_info(self):
        """Test model info"""
        model = PlantDiseaseDetectorV2(num_classes=15, pretrained=False)
        info = model.get_model_info()
        assert 'name' in info
        assert 'backbone' in info
        assert 'EfficientNet' in info['backbone']
