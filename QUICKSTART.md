# 快速开始指南

## ✅ 项目文件已全部生成

所有必要的文件都已创建完成，可以直接使用！

## 📁 文件结构

```
face_race_service/
├── 📄 requirements.txt          # 依赖包列表
├── 📄 README.md                 # 项目说明
├── 📄 USAGE.md                  # 详细使用指南
├── 📄 QUICKSTART.md             # 本文件（快速开始）
│
├── training_service/            # 训练服务（已完成训练可跳过）
│   └── app/
│       └── train_race_model.py
│
├── inference_service/           # 推理服务（核心代码）
│   └── app/
│       ├── main.py              # FastAPI 服务入口
│       ├── services/            # 核心服务
│       │   ├── model_loader.py      # 模型加载器
│       │   ├── face_detector.py     # 人脸检测
│       │   └── race_classifier.py   # 种族分类
│       └── api/
│           └── v1/
│               └── routes.py        # API 路由
│
├── demos/                       # 演示脚本（直接使用）
│   ├── camera_demo.py           # ✨ 摄像头实时识别
│   └── image_demo.py            # ✨ 图片识别
│
└── models/                      # 训练好的模型（训练后自动生成）
    └── race_model.pth
```

## 🚀 三步开始使用

### 第一步：确认模型已训练

确认 `face_race_service/models/race_model.pth` 文件存在。

如果还没有，先训练：
```bash
python -m training_service.app.train_race_model
```

### 第二步：安装依赖（如果还没安装）

```bash
cd face_race_service
pip install -r requirements.txt
```

### 第三步：开始使用

#### 方式 A：摄像头实时识别（最简单）⭐

```bash
python demos/camera_demo.py
```

- 自动打开摄像头
- 实时识别画面中的人脸
- 绿色框 = 黑人，蓝色框 = 其他人种
- 按 **Q** 键退出

#### 方式 B：识别图片

```bash
python demos/image_demo.py <图片路径>
```

示例：
```bash
python demos/image_demo.py test.jpg
python demos/image_demo.py test.jpg -o result.jpg
```

#### 方式 C：启动 API 服务

```bash
python -m inference_service.app.main
```

然后访问 http://localhost:8000/docs 查看 API 文档

---

## 📝 常用命令汇总

```bash
# 切换到项目目录
cd "D:\c++\地址识别项目\face_race_service"

# 摄像头识别
python demos/camera_demo.py

# 图片识别
python demos/image_demo.py test.jpg

# 启动 API 服务
python -m inference_service.app.main

# 训练模型（如果还没训练）
python -m training_service.app.train_race_model
```

---

## 🎯 核心功能说明

### 1. 摄像头实时识别 (`camera_demo.py`)
- ✅ 实时视频流处理
- ✅ 自动人脸检测
- ✅ 实时种族分类
- ✅ 可视化结果展示

### 2. 图片识别 (`image_demo.py`)
- ✅ 单张图片处理
- ✅ 多人脸检测
- ✅ 批量分类
- ✅ 结果保存

### 3. REST API (`main.py`)
- ✅ HTTP 接口
- ✅ 支持图片上传
- ✅ JSON 格式返回
- ✅ Swagger 文档

---

## ⚠️ 常见问题快速解决

**问题1：找不到模型文件**
- 解决：先运行训练脚本生成模型

**问题2：摄像头无法打开**
- 解决：检查摄像头是否被占用，或修改摄像头编号（0 改为 1）

**问题3：导入错误**
- 解决：确保在 `face_race_service` 目录下运行，或使用 `python -m` 方式

---

## 📚 更多文档

- [完整使用指南](USAGE.md) - 详细的使用说明和 API 文档
- [项目说明](README.md) - 项目介绍和技术栈

---

## ✨ 开始使用吧！

现在你可以直接运行：

```bash
python demos/camera_demo.py
```

享受人脸识别系统的强大功能！🎉

