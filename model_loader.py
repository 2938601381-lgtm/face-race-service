"""
模型加载器：加载训练好的种族分类模型
"""
import torch
from pathlib import Path
from torch import nn
from torchvision import models

from ..core.config import load_config


def build_race_model(num_classes: int = 2) -> nn.Module:
    """构建种族分类模型（与训练时保持一致）"""
    model = models.resnet18(weights=models.ResNet18_Weights.IMAGENET1K_V1)
    in_features = model.fc.in_features
    model.fc = nn.Linear(in_features, num_classes)
    return model


class RaceModelLoader:
    """模型加载器单例"""
    _instance = None
    _model = None
    _class_names = None
    _device = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(RaceModelLoader, cls).__new__(cls)
        return cls._instance

    def load_model(self, config_path: str = "configs/config.dev.yaml"):
        """加载训练好的模型"""
        if self._model is not None:
            return self._model, self._class_names

        cfg = load_config(config_path)
        infer_cfg = cfg.get("inference", {})
        model_path_str = infer_cfg.get("model_path", "models/race_model.pth")

        # 解析模型路径（相对于项目根目录）
        # __file__ = face_race_service/inference_service/app/services/model_loader.py
        # parents[0] = face_race_service/inference_service/app/services/
        # parents[1] = face_race_service/inference_service/app/
        # parents[2] = face_race_service/inference_service/
        # parents[3] = face_race_service/
        current_file = Path(__file__).resolve()
        project_root = current_file.parents[3]  # inference_service/app/services/ -> face_race_service//
        model_path = project_root / model_path_str if not Path(model_path_str).is_absolute() else Path(model_path_str)

        if not model_path.exists():
            raise FileNotFoundError(f"模型文件不存在: {model_path}")

        self._device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        
        # 加载模型检查点
        checkpoint = torch.load(model_path, map_location=self._device, weights_only=False)
        self._class_names = checkpoint.get("class_names", ["black", "non_black"])
        num_classes = len(self._class_names)

        # 构建并加载模型
        self._model = build_race_model(num_classes=num_classes)
        self._model.load_state_dict(checkpoint["model_state"])
        self._model.to(self._device)
        self._model.eval()

        print(f"[INFO] 模型加载成功: {model_path}")
        print(f"[INFO] 类别标签: {self._class_names}")
        print(f"[INFO] 使用设备: {self._device}")

        return self._model, self._class_names

    @property
    def model(self):
        if self._model is None:
            self.load_model()
        return self._model

    @property
    def class_names(self):
        if self._class_names is None:
            self.load_model()
        return self._class_names

    @property
    def device(self):
        if self._device is None:
            self._device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        return self._device

