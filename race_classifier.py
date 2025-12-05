"""
种族分类器：使用训练好的模型对人脸进行种族分类
"""
import cv2
import torch
import numpy as np
from PIL import Image
from torchvision import transforms
from typing import Tuple, List, Dict

from .model_loader import RaceModelLoader


class RaceClassifier:
    """种族分类器"""
    
    def __init__(self):
        self.model_loader = RaceModelLoader()
        self.model = None
        self.class_names = None
        self.device = None
        
        # 与训练时一致的预处理
        self.transform = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize(
                mean=[0.485, 0.456, 0.406],
                std=[0.229, 0.224, 0.225]
            )
        ])
        
        self._load_model()
    
    def _load_model(self):
        """加载模型"""
        self.model, self.class_names = self.model_loader.load_model()
        self.device = self.model_loader.device
    
    def classify_face(self, face_image: np.ndarray) -> Dict[str, any]:
        """
        对单个人脸进行种族分类
        
        Args:
            face_image: BGR 格式的人脸图片 (numpy array)
            
        Returns:
            包含类别、置信度等信息的字典
        """
        # 转换为 RGB 并转为 PIL Image
        rgb_image = cv2.cvtColor(face_image, cv2.COLOR_BGR2RGB)
        pil_image = Image.fromarray(rgb_image)
        
        # 预处理
        img_tensor = self.transform(pil_image).unsqueeze(0).to(self.device)
        
        # 推理
        with torch.no_grad():
            outputs = self.model(img_tensor)
            probs = torch.softmax(outputs, dim=1)[0]
            confidence, pred_idx = torch.max(probs, 0)
            
            label = self.class_names[pred_idx.item()]
            conf = confidence.item()
            
            # 获取所有类别的概率
            all_probs = {
                name: probs[i].item() 
                for i, name in enumerate(self.class_names)
            }
        
        return {
            "label": label,
            "confidence": conf,
            "is_black": (label == "black"),
            "probabilities": all_probs
        }
    
    def classify_faces_batch(self, face_images: List[np.ndarray]) -> List[Dict[str, any]]:
        """
        批量分类多个人脸
        
        Args:
            face_images: 人脸图片列表
            
        Returns:
            分类结果列表
        """
        results = []
        for face_img in face_images:
            result = self.classify_face(face_img)
            results.append(result)
        return results
