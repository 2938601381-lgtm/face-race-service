"""
人脸检测器：使用 OpenCV Haar Cascade 检测人脸
"""
import cv2
import numpy as np
from typing import List, Tuple


class FaceDetector:
    """人脸检测器"""
    
    def __init__(self):
        # 加载 OpenCV 自带的人脸检测器
        cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        self.face_cascade = cv2.CascadeClassifier(cascade_path)
        
        if self.face_cascade.empty():
            raise RuntimeError("无法加载人脸检测模型")

    def detect_faces(self, image: np.ndarray, scale_factor: float = 1.3, min_neighbors: int = 5) -> List[Tuple[int, int, int, int]]:
        """
        检测图片中的人脸
        
        Args:
            image: BGR 格式的图片 (numpy array)
            scale_factor: 图像缩放因子
            min_neighbors: 最小邻居数（用于过滤误检）
            
        Returns:
            人脸边界框列表，每个元素为 (x, y, w, h)
        """
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(
            gray, 
            scaleFactor=scale_factor, 
            minNeighbors=min_neighbors,
            minSize=(30, 30)  # 最小人脸尺寸
        )
        
        return [(x, y, w, h) for (x, y, w, h) in faces]

    def extract_face_region(self, image: np.ndarray, bbox: Tuple[int, int, int, int], padding: int = 10) -> np.ndarray:
        """
        从图片中提取人脸区域
        
        Args:
            image: 原始图片
            bbox: 人脸边界框 (x, y, w, h)
            padding: 边界扩展像素数
            
        Returns:
            裁剪后的人脸图片
        """
        x, y, w, h = bbox
        h_img, w_img = image.shape[:2]
        
        # 添加 padding，但不超过图片边界
        x1 = max(0, x - padding)
        y1 = max(0, y - padding)
        x2 = min(w_img, x + w + padding)
        y2 = min(h_img, y + h + padding)
        
        return image[y1:y2, x1:x2]

