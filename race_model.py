from torch import nn
from torchvision import models


def build_race_model(num_classes: int = 2) -> nn.Module:
    """
    使用 ResNet18 作为特征抽取 backbone，替换最后一层为 num_classes 分类。
    """
    model = models.resnet18(weights=models.ResNet18_Weights.IMAGENET1K_V1)
    in_features = model.fc.in_features
    model.fc = nn.Linear(in_features, num_classes)
    return model



