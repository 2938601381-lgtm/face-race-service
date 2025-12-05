"""
摄像头实时识别演示：使用摄像头进行实时人脸种族识别
"""
import cv2
import sys
import os
import time
from pathlib import Path
from datetime import datetime

# 添加项目路径到 sys.path
project_root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(project_root))

from inference_service.app.services.face_detector import FaceDetector
from inference_service.app.services.race_classifier import RaceClassifier


def check_opencv_gui():
    """检查 OpenCV 是否支持 GUI 显示"""
    try:
        # 尝试创建一个测试窗口
        import numpy as np
        test_img = np.zeros((100, 100, 3), dtype=np.uint8)
        cv2.namedWindow("__test_gui__", cv2.WINDOW_NORMAL)
        cv2.imshow("__test_gui__", test_img)
        cv2.waitKey(1)
        cv2.destroyWindow("__test_gui__")
        return True
    except (cv2.error, AttributeError):
        return False


def main():
    """主函数：实时摄像头识别"""
    print("[INFO] 初始化人脸检测器和分类器...")
    face_detector = FaceDetector()
    race_classifier = RaceClassifier()
    
    # 检查 OpenCV GUI 支持
    gui_available = check_opencv_gui()
    if not gui_available:
        print("[WARN] OpenCV 不支持 GUI 显示窗口")
        print("[INFO] 将使用文本输出模式，识别结果将保存到文件")
        print("[TIP] 如果想显示窗口，请安装: pip install opencv-contrib-python")
        save_output = True
        output_dir = Path("outputs")
        output_dir.mkdir(exist_ok=True)
    else:
        save_output = False
        print("[INFO] GUI 模式：将在窗口中显示实时画面")

    print("[INFO] 打开摄像头...")
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("[ERROR] 无法打开摄像头")
        return
    
    # 设置摄像头分辨率（可选）
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    
    print("[INFO] 开始识别（按 Q 键退出或 Ctrl+C）...")
    
    frame_count = 0
    skip_frames = 2  # 每 N 帧处理一次，提高性能
    save_count = 0
    
    # 用于平滑检测结果的缓存
    detected_faces_cache = {}  # 存储上一帧的检测结果
    cache_decay = 0.7  # 缓存衰减系数（用于位置平滑）
    
    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                print("[ERROR] 无法读取摄像头画面")
                break
            
            frame_count += 1
            
            # 每隔几帧处理一次（降低计算量）
            if frame_count % skip_frames == 0:
                # 检测人脸
                faces_bbox = face_detector.detect_faces(frame)
                
                # 更新缓存：平滑处理检测结果
                current_faces = {}
                for i, bbox in enumerate(faces_bbox):
                    x, y, w, h = bbox
                    center_x, center_y = x + w // 2, y + h // 2
                    
                    # 尝试匹配上一帧的检测结果（基于中心点距离）
                    matched = False
                    min_distance = float('inf')
                    matched_key = None
                    
                    for key, cached in detected_faces_cache.items():
                        cached_center = (cached['bbox'][0] + cached['bbox'][2] // 2,
                                       cached['bbox'][1] + cached['bbox'][3] // 2)
                        distance = ((center_x - cached_center[0]) ** 2 + 
                                   (center_y - cached_center[1]) ** 2) ** 0.5
                        if distance < 100 and distance < min_distance:  # 100像素内的认为是同一个人
                            min_distance = distance
                            matched_key = key
                            matched = True
                    
                    if matched and matched_key in detected_faces_cache:
                        # 使用缓存数据进行位置平滑
                        cached = detected_faces_cache[matched_key]
                        # 使用指数移动平均平滑位置
                        smooth_x = int(cached['bbox'][0] * cache_decay + x * (1 - cache_decay))
                        smooth_y = int(cached['bbox'][1] * cache_decay + y * (1 - cache_decay))
                        smooth_w = int(cached['bbox'][2] * cache_decay + w * (1 - cache_decay))
                        smooth_h = int(cached['bbox'][3] * cache_decay + h * (1 - cache_decay))
                        smooth_bbox = (smooth_x, smooth_y, smooth_w, smooth_h)
                        # 保持之前的分类结果（避免频繁切换）
                        result = cached['result']
                    else:
                        # 新的检测结果，进行分类
                        face_region = face_detector.extract_face_region(frame, bbox)
                        result = race_classifier.classify_face(face_region)
                        smooth_bbox = bbox
                    
                    current_faces[i] = {
                        'bbox': smooth_bbox,
                        'result': result
                    }
                
                # 更新缓存
                detected_faces_cache = current_faces
                
                if len(faces_bbox) > 0:
                    print(f"\n[检测] 发现 {len(faces_bbox)} 个人脸", end='', flush=True)
                
                # 对每个人脸进行分类并绘制结果
                for i, face_data in detected_faces_cache.items():
                    bbox = face_data['bbox']
                    result = face_data['result']
                    x, y, w, h = bbox
                    
                    # 绘制边界框（黑色用绿色，其他用蓝色）
                    color = (0, 255, 0) if result["is_black"] else (255, 0, 0)
                    cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
                    
                    # 准备显示文本
                    label = result["label"]
                    conf = result["confidence"]
                    label_text = f"{label} ({conf:.2f})"
                    
                    # 绘制标签背景
                    (text_width, text_height), _ = cv2.getTextSize(
                        label_text, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2
                    )
                    cv2.rectangle(
                        frame,
                        (x, y - text_height - 10),
                        (x + text_width + 10, y),
                        color,
                        cv2.FILLED
                    )
                    
                    # 绘制标签文字
                    cv2.putText(
                        frame,
                        label_text,
                        (x + 5, y - 5),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.6,
                        (255, 255, 255),
                        2
                    )
                    
                    # 只在首次检测或结果变化时输出文本（避免刷屏）
                    if frame_count % (skip_frames * 10) == 0:
                        status = "✓ 黑人" if result["is_black"] else "○ 其他人种"
                        print(f"\n  人脸 {i+1}: {status} | 标签: {label} | 置信度: {conf:.4f}", end='', flush=True)
                
                # 如果启用保存模式且检测到人脸，保存图片
                if save_output and len(faces_bbox) > 0:
                    save_count += 1
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3]
                    output_path = output_dir / f"result_{timestamp}.jpg"
                    cv2.imwrite(str(output_path), frame)
                    if save_count % 10 == 0:  # 每10次输出一次提示
                        print(f"[INFO] 已保存 {save_count} 张结果图片到 {output_dir}")
            else:
                # 即使不处理，也绘制缓存的检测结果（保持显示稳定性）
                for i, face_data in detected_faces_cache.items():
                    bbox = face_data['bbox']
                    result = face_data['result']
                    x, y, w, h = bbox
                    
                    # 绘制边界框
                    color = (0, 255, 0) if result["is_black"] else (255, 0, 0)
                    cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
                    
                    # 准备显示文本
                    label = result["label"]
                    conf = result["confidence"]
                    label_text = f"{label} ({conf:.2f})"
                    
                    # 绘制标签背景
                    (text_width, text_height), _ = cv2.getTextSize(
                        label_text, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2
                    )
                    cv2.rectangle(
                        frame,
                        (x, y - text_height - 10),
                        (x + text_width + 10, y),
                        color,
                        cv2.FILLED
                    )
                    
                    # 绘制标签文字
                    cv2.putText(
                        frame,
                        label_text,
                        (x + 5, y - 5),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.6,
                        (255, 255, 255),
                        2
                    )

            # 显示画面（如果支持 GUI）
            if gui_available:
                cv2.imshow("人脸种族识别 (按 Q 退出)", frame)
                # 按 Q 键退出
                if cv2.waitKey(1) & 0xFF in (ord('q'), ord('Q')):
                    break
            else:
                # 无 GUI 模式，使用 Ctrl+C 退出
                time.sleep(0.1)  # 避免 CPU 占用过高
    except KeyboardInterrupt:
        print("\n[INFO] 用户中断")
    
    finally:
        cap.release()
        if gui_available:
            cv2.destroyAllWindows()
        print("[INFO] 摄像头已关闭")
        if save_output and save_count > 0:
            print(f"[INFO] 共保存 {save_count} 张结果图片到 {output_dir} 目录")


if __name__ == "__main__":
    main()

