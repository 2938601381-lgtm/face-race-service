# 项目链接汇总

## 📍 本地开发链接

### 1. API 服务文档（Swagger UI）

启动 API 服务后，访问以下链接：

```
http://localhost:8000/docs
```

**Swagger UI 功能：**
- 查看所有 API 接口
- 在线测试接口
- 查看请求/响应格式
- 下载 API 文档

### 2. API 服务根路径

```
http://localhost:8000/
```

返回服务基本信息：
```json
{
  "message": "人脸种族识别服务",
  "docs": "/docs",
  "health": "/api/v1/face/health"
}
```

### 3. 健康检查接口

```
http://localhost:8000/api/v1/face/health
```

返回：
```json
{
  "status": "ok",
  "service": "face_race_inference"
}
```

### 4. 图片识别接口

```
POST http://localhost:8000/api/v1/face/infer
Content-Type: multipart/form-data

参数：file (图片文件)
```

---

## 🌐 部署后的链接（示例）

### 本地网络访问（同一局域网）

如果部署在同一局域网，其他设备可以访问：

```
http://<你的IP地址>:8000/docs
```

**查看本机 IP：**
- Windows: `ipconfig` → 查找 IPv4 地址
- Linux/Mac: `ifconfig` 或 `ip addr`

示例：
```
http://192.168.1.100:8000/docs
```

### 服务器部署

如果部署到云服务器（如阿里云、腾讯云）：

```
http://<服务器公网IP>:8000/docs
```

或使用域名：
```
https://your-domain.com/docs
```

---

## 📁 GitHub/GitLab 仓库链接（如果上传代码）

### GitHub 仓库链接格式

```
https://github.com/<用户名>/<仓库名>
```

**示例：**
```
https://github.com/yourusername/face-race-service
```

### 仓库结构展示链接

```
https://github.com/<用户名>/<仓库名>/tree/main
```

### 代码文件直接链接

```
https://github.com/<用户名>/<仓库名>/blob/main/README.md
```

### Releases 发布链接（如果发布版本）

```
https://github.com/<用户名>/<仓库名>/releases
```

---

## 📊 项目文档链接

### 主要文档

| 文档 | 本地路径 | 在线链接（如果托管） |
|------|---------|---------------------|
| 项目说明 | `README.md` | `https://github.com/.../README.md` |
| 使用指南 | `USAGE.md` | `https://github.com/.../USAGE.md` |
| 快速开始 | `QUICKSTART.md` | `https://github.com/.../QUICKSTART.md` |
| 面试答案 | `INTERVIEW_ANSWER.md` | `https://github.com/.../INTERVIEW_ANSWER.md` |
| 面试简短版 | `INTERVIEW_SHORT.md` | `https://github.com/.../INTERVIEW_SHORT.md` |

---

## 🔗 快速访问脚本

创建快速访问脚本，一键打开常用链接：

### Windows 批处理脚本

创建 `open_links.bat`：

```batch
@echo off
echo 正在打开项目链接...

echo.
echo [1] API 文档 (Swagger UI)
start http://localhost:8000/docs

echo.
echo [2] API 健康检查
start http://localhost:8000/api/v1/face/health

echo.
echo [3] 项目根路径
start http://localhost:8000/

echo.
echo 链接已打开！
pause
```

### Python 脚本

创建 `open_links.py`：

```python
import webbrowser
import time

links = {
    "API 文档 (Swagger UI)": "http://localhost:8000/docs",
    "API 健康检查": "http://localhost:8000/api/v1/face/health",
    "项目根路径": "http://localhost:8000/",
}

print("正在打开项目链接...\n")

for name, url in links.items():
    print(f"打开: {name}")
    webbrowser.open(url)
    time.sleep(0.5)

print("\n所有链接已打开！")
```

---

## 📝 项目展示链接模板

### 项目 README 中的徽章（Badges）

如果上传到 GitHub，可以在 README.md 中添加徽章：

```markdown
# 项目名称

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-orange.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

[![API Docs](https://img.shields.io/badge/API-Docs-blue)](http://localhost:8000/docs)
[![Demo Video](https://img.shields.io/badge/Demo-Video-red)](https://youtube.com/...)
```

### 项目展示页面链接

如果部署到 GitHub Pages 或其他静态站点：

```
https://<用户名>.github.io/<仓库名>
```

---

## 🚀 部署服务链接示例

### Docker 部署

如果使用 Docker 部署：

```bash
# 构建镜像
docker build -t face-race-service .

# 运行容器
docker run -p 8000:8000 face-race-service
```

访问：
```
http://localhost:8000/docs
```

### Docker Compose 部署

如果有 `docker-compose.yml`：

```bash
docker-compose up -d
```

访问：
```
http://localhost:8000/docs
```

---

## 📱 移动端访问（本地网络）

在同一 WiFi 下，手机浏览器可以访问：

```
http://<你的电脑IP>:8000/docs
```

示例：
```
http://192.168.1.100:8000/docs
```

---

## 🔐 HTTPS 部署链接（生产环境）

如果使用 HTTPS：

```
https://your-domain.com/docs
```

需要配置：
- SSL 证书（Let's Encrypt 免费）
- Nginx 反向代理
- 域名解析

---

## 📋 链接清单（复制备用）

### 本地开发
- API 文档: `http://localhost:8000/docs`
- 健康检查: `http://localhost:8000/api/v1/face/health`
- 项目根: `http://localhost:8000/`
- 图片识别接口: `POST http://localhost:8000/api/v1/face/infer`

### 代码仓库（需要替换为实际链接）
- GitHub 仓库: `https://github.com/yourusername/face-race-service`
- 文档: `https://github.com/yourusername/face-race-service/blob/main/README.md`
- 问题反馈: `https://github.com/yourusername/face-race-service/issues`

### 演示和展示
- 演示视频: `https://youtube.com/...` （如果有）
- 在线演示: `https://your-demo.com` （如果部署）
- API 测试: `https://your-api.com/docs`

---

## 💡 如何获取你的实际链接

### 1. 获取本机 IP 地址

**Windows:**
```powershell
ipconfig
# 查找 "IPv4 地址"
```

**Linux/Mac:**
```bash
ifconfig
# 或
ip addr show
```

### 2. 测试 API 服务

```bash
# 启动服务
python -m inference_service.app.main

# 在浏览器访问
http://localhost:8000/docs
```

### 3. 创建 GitHub 仓库链接

1. 在 GitHub 创建新仓库
2. 上传代码
3. 复制仓库 URL
4. 更新本文档中的链接

---

## 🎯 面试时使用的链接

### 准备演示链接

**本地演示：**
- 准备一个演示视频（录屏）
- 或者现场运行程序展示

**在线演示（如果有）：**
- 部署到云服务器
- 提供访问链接给面试官
- 示例：`http://demo.yourname.com/docs`

### 项目代码链接

**GitHub 链接：**
```
https://github.com/yourusername/face-race-service
```

**重点文件链接：**
- 架构设计：`https://github.com/.../inference_service/app/main.py`
- 核心算法：`https://github.com/.../demos/camera_demo.py`
- 训练脚本：`https://github.com/.../training_service/app/train_race_model.py`

---

## ✅ 检查清单

在面试前，确保以下链接可用：

- [ ] API 服务可以正常启动
- [ ] `http://localhost:8000/docs` 可以访问
- [ ] 演示脚本可以正常运行
- [ ] 代码已上传到 GitHub（如果打算分享）
- [ ] README.md 中的链接都已更新
- [ ] 准备好演示视频或截图

---

**提示：** 记得根据你的实际部署情况更新这些链接！

