import torch.nn as nn
from torchvision.models import resnet18, ResNet18_Weights

def get_feature_extractor(device):
    model = resnet18(weights=ResNet18_Weights.DEFAULT)
    model.fc = nn.Identity()  # remove classifier
    model = model.to(device)
    model.eval()
    return model