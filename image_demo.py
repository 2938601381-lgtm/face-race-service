"""
图片识别演示：识别单张图片中的人脸种族
"""
import cv2
import sys
from pathlib import Path

# 添加项目路径到 sys.path
project_root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(project_root))

from inference_service.app.services.face_detector import FaceDetector
from inference_service.app.services.race_classifier import RaceClassifier


def process_image(image_path: str, output_path: str = None):
    """
    处理单张图片
    
    Args:
        image_path: 输入图片路径
        output_path: 输出图片路径（可选，如果为 None 则显示图片）
    """
    print(f"[INFO] 加载图片: {image_path}")
    image = cv2.imread(image_path)
    
    if image is None:
        print(f"[ERROR] 无法加载图片: {image_path}")
        return
    
    print("[INFO] 初始化人脸检测器和分类器...")
    face_detector = FaceDetector()
    race_classifier = RaceClassifier()
    
    print("[INFO] 检测人脸...")
    faces_bbox = face_detector.detect_faces(image)
    
    if len(faces_bbox) == 0:
        print("[WARN] 未检测到人脸")
        cv2.imshow("结果", image)
        cv2.waitKey(0)
        return
    
    print(f"[INFO] 检测到 {len(faces_bbox)} 个人脸")
    
    # 创建结果图片副本
    result_image = image.copy()
    black_count = 0
    
    # 对每个人脸进行分类
    for i, bbox in enumerate(faces_bbox, 1):
        x, y, w, h = bbox
        
        # 提取人脸区域
        face_region = face_detector.extract_face_region(result_image, bbox)
        
        # 分类
        print(f"[INFO] 正在识别第 {i} 个人脸...")
        result = race_classifier.classify_face(face_region)
        
        if result["is_black"]:
            black_count += 1
        
        # 绘制边界框（黑色用绿色，其他用蓝色）
        color = (0, 255, 0) if result["is_black"] else (255, 0, 0)
        cv2.rectangle(result_image, (x, y), (x + w, y + h), color, 2)
        
        # 准备显示文本
        label = result["label"]
        conf = result["confidence"]
        label_text = f"{label} ({conf:.2f})"
        
        # 绘制标签背景
        (text_width, text_height), _ = cv2.getTextSize(
            label_text, cv2.FONT_HERSHEY_SIMPLEX, 0.7, 2
        )
        cv2.rectangle(
            result_image,
            (x, y - text_height - 10),
            (x + text_width + 10, y),
            color,
            cv2.FILLED
        )
        
        # 绘制标签文字
        cv2.putText(
            result_image,
            label_text,
            (x + 5, y - 5),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )
        
        print(f"  类别: {label}, 置信度: {conf:.4f}")
    
    # 在图片上显示统计信息
    stats_text = f"Total: {len(faces_bbox)} | Black: {black_count} | Others: {len(faces_bbox) - black_count}"
    cv2.putText(
        result_image,
        stats_text,
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 0, 255),
        2
    )
    
    print(f"\n[INFO] 识别完成!")
    print(f"  总人数: {len(faces_bbox)}")
    print(f"  黑人: {black_count}")
    print(f"  其他人种: {len(faces_bbox) - black_count}")
    
    # 保存或显示结果
    if output_path:
        cv2.imwrite(output_path, result_image)
        print(f"[INFO] 结果已保存到: {output_path}")
    else:
        cv2.imshow("识别结果 (按任意键关闭)", result_image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()


def main():
    """主函数"""
    import argparse
    
    parser = argparse.ArgumentParser(description="图片人脸种族识别")
    parser.add_argument("image_path", type=str, help="输入图片路径")
    parser.add_argument("-o", "--output", type=str, default=None, help="输出图片路径（可选）")
    
    args = parser.parse_args()
    
    process_image(args.image_path, args.output)


if __name__ == "__main__":
    main()

