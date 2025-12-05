# 人脸种族识别系统使用指南

## 项目结构

```
face_race_service/
├── training_service/      # 训练服务
│   └── app/
│       └── train_race_model.py
├── inference_service/     # 推理服务（API）
│   └── app/
│       ├── main.py        # FastAPI 服务入口
│       ├── services/      # 核心服务模块
│       └── api/           # API 路由
├── demos/                 # 演示脚本
│   ├── camera_demo.py     # 摄像头实时识别
│   └── image_demo.py      # 图片识别
├── data/                  # 训练数据
│   └── dataset/
│       ├── black/
│       └── non_black/
├── models/                # 训练好的模型
│   └── race_model.pth
└── configs/               # 配置文件
    └── config.dev.yaml
```

---

## 一、环境准备

### 1.1 安装依赖

```bash
cd face_race_service
pip install -r requirements.txt
```

### 1.2 确认模型文件

确保训练完成后，`models/race_model.pth` 文件存在。

---

## 二、使用方法

### 方法 1：摄像头实时识别（推荐）

直接在 PyCharm Terminal 或命令行运行：

```bash
cd "D:\c++\地址识别项目\face_race_service"
python demos/camera_demo.py
```

**功能：**
- 打开摄像头实时检测人脸
- 自动识别每个人脸的种族
- 在画面上显示识别结果（绿色框 = 黑人，蓝色框 = 其他人种）
- 按 **Q** 键退出

**界面说明：**
- 绿色边界框：识别为黑人（black）
- 蓝色边界框：识别为其他人种（non_black）
- 标签显示：`类别 (置信度)`，例如：`black (0.95)`

---

### 方法 2：图片识别

识别单张图片中的人脸：

```bash
cd "D:\c++\地址识别项目\face_race_service"
python demos/image_demo.py <图片路径>
```

**示例：**
```bash
# 识别图片并显示结果窗口
python demos/image_demo.py test_image.jpg

# 识别图片并保存结果
python demos/image_demo.py test_image.jpg -o result.jpg
```

**参数说明：**
- `<图片路径>`：要识别的图片文件路径（必需）
- `-o` 或 `--output`：输出图片路径（可选，不指定则只显示）

**输出：**
- 在图片上绘制边界框和标签
- 在终端显示统计信息（总人数、黑人数量、其他人种数量）

---

### 方法 3：REST API 服务

启动 FastAPI 服务，提供 HTTP API 接口：

#### 启动服务

```bash
cd "D:\c++\地址识别项目\face_race_service"
python -m inference_service.app.main
```

服务启动后，默认地址：`http://localhost:8000`

#### API 文档

访问 Swagger UI 文档：
```
http://localhost:8000/docs
```

#### API 接口

**1. 健康检查**
```
GET http://localhost:8000/api/v1/face/health
```

**2. 图片识别**
```
POST http://localhost:8000/api/v1/face/infer
Content-Type: multipart/form-data

参数：
- file: 图片文件（表单数据）
```

**响应示例：**
```json
{
  "faces": [
    {
      "bbox": [100, 150, 200, 250],
      "label": "black",
      "confidence": 0.95,
      "is_black": true,
      "probabilities": {
        "black": 0.95,
        "non_black": 0.05
      }
    }
  ],
  "total_faces": 1,
  "black_count": 1,
  "non_black_count": 0
}
```

#### 使用 Python 调用 API

```python
import requests

url = "http://localhost:8000/api/v1/face/infer"
files = {"file": open("test_image.jpg", "rb")}
response = requests.post(url, files=files)
result = response.json()
print(result)
```

#### 使用 curl 调用 API

```bash
curl -X POST "http://localhost:8000/api/v1/face/infer" \
  -F "file=@test_image.jpg"
```

---

## 三、常见问题

### Q1: 摄像头无法打开

**解决方案：**
- 检查摄像头是否被其他程序占用
- 尝试修改 `camera_demo.py` 中的摄像头编号：
  ```python
  cap = cv2.VideoCapture(0)  # 改为 1 或 2
  ```

### Q2: 识别速度慢

**解决方案：**
- `camera_demo.py` 中已经设置了跳帧处理（每 2 帧处理一次）
- 可以增加 `skip_frames` 的值来进一步降低计算量
- 降低摄像头分辨率（修改 `cap.set` 相关代码）

### Q3: 模型文件找不到

**错误：** `FileNotFoundError: 模型文件不存在`

**解决方案：**
- 确保已经完成模型训练
- 检查 `models/race_model.pth` 文件是否存在
- 确认配置文件 `configs/config.dev.yaml` 中的 `model_path` 路径正确

### Q4: 导入错误（ModuleNotFoundError）

**解决方案：**
- 确保在项目根目录（`face_race_service/`）下运行脚本
- 或者使用模块方式运行：
  ```bash
  python -m demos.camera_demo
  ```

### Q5: 识别准确率不高

**可能原因：**
- 训练数据量不足
- 光线条件不佳
- 人脸角度偏斜
- 摄像头分辨率太低

**建议：**
- 增加训练数据量（每个类别至少 1000+ 张）
- 确保光线充足，人脸清晰
- 正面对准摄像头

---

## 四、性能优化建议

1. **使用 GPU 加速**（如果有 NVIDIA 显卡）
   - 安装 CUDA 版本的 PyTorch
   - 模型会自动使用 GPU

2. **批量处理**
   - 如果有多张图片，可以使用 FastAPI 服务的批量接口

3. **降低处理频率**
   - 摄像头识别时可以跳过部分帧（已实现）

---

## 五、项目报告要点

在你的项目报告中，可以强调以下技术特点：

1. **企业级架构**
   - 训练服务与推理服务分离
   - RESTful API 标准化接口
   - 模块化设计，易于维护和扩展

2. **技术栈**
   - PyTorch + ResNet18 迁移学习
   - OpenCV 人脸检测
   - FastAPI 高性能 Web 框架

3. **功能特性**
   - 实时摄像头识别
   - 图片批量识别
   - API 服务化部署

---

## 六、下一步扩展

如果需要进一步优化，可以考虑：

1. 使用更先进的人脸检测器（MTCNN、RetinaFace）
2. 增加人脸质量评估（模糊度、亮度）
3. 添加模型热更新功能
4. 增加日志和监控系统
5. 容器化部署（Docker）

---

## 联系支持

如有问题，请检查：
- 日志输出信息
- 错误堆栈跟踪
- 配置文件路径是否正确

