# 数据集下载与准备指南

## 推荐数据集（按优先级排序）

### 1. UTKFace 数据集 ⭐⭐⭐⭐⭐（最推荐）

**优点：**
- 包含年龄、性别、种族标签（在文件名中）
- 数据质量好，标签准确
- 可直接使用脚本自动分类

**下载方式：**

#### 方式A：官方下载（需要申请）
- 访问：https://susanqq.github.io/UTKFace/
- 填写申请表，等待邮件回复

#### 方式B：GitHub 镜像（快速下载）
```bash
# 使用 wget 或浏览器下载
# 链接示例（请确认最新链接）：
# https://github.com/zhangxiangxiao/Crepe (可能有镜像链接)
```

#### 方式C：Kaggle 数据集
- 搜索 "UTKFace" 在 Kaggle
- 可能需要注册 Kaggle 账号

**准备数据：**
下载后解压到一个目录（如 `utkface_raw/`），然后运行：
```bash
cd face_race_service
python scripts/prepare_utkface_data.py ../utkface_raw data/dataset
```

---

### 2. FairFace 数据集 ⭐⭐⭐⭐

**优点：**
- 专门用于公平性研究
- 包含 7 种种族分类
- 标签清晰准确

**下载方式：**
- GitHub: https://github.com/joojs/fairface
- 或搜索 "FairFace dataset download"

**准备数据：**
需要根据 FairFace 的标注文件（CSV）来分类图片到 `black/` 和 `non_black/` 文件夹。

---

### 3. CelebA 数据集 ⭐⭐⭐

**优点：**
- 数据量大（约 20 万张）
- 图片质量高

**缺点：**
- 需要额外标注种族信息（或使用预训练模型辅助标注）

**下载方式：**
- 官网：http://mmlab.ie.cuhk.edu.hk/projects/CelebA.html
- 可能需要注册账号

---

### 4. 其他公开数据集

#### FFHQ (Flickr-Faces-HQ)
- GitHub: https://github.com/NVlabs/ffhq-dataset
- 需要标注种族

#### WIDER FACE
- 官网：http://shuoyang1213.me/WIDERFACE/
- 主要用于人脸检测，需要标注种族

---

## 快速开始（使用 UTKFace）

1. **下载数据集**
   ```bash
   # 创建临时目录
   mkdir utkface_download
   cd utkface_download
   
   # 下载 UTKFace 数据集（请使用实际下载链接）
   # wget https://example.com/UTKFace.tar.gz
   # tar -xzf UTKFace.tar.gz
   ```

2. **自动分类数据**
   ```bash
   cd face_race_service
   python scripts/prepare_utkface_data.py ../utkface_download/UTKFace data/dataset
   ```

3. **验证数据**
   ```bash
   # 检查数据量
   ls data/dataset/black | wc -l
   ls data/dataset/non_black | wc -l
   ```

4. **开始训练**
   ```bash
   python -m face_race_service.training_service.app.train_race_model
   ```

---

## 注意事项

⚠️ **伦理与法律提醒：**
- 本数据集仅用于学术研究和算法实验
- 严禁用于歧视性用途或自动化决策系统
- 使用数据集时请遵守相关数据集的使用协议

⚠️ **数据质量建议：**
- 每个类别建议至少 1000+ 张图片以获得较好效果
- 确保数据平衡（black 和 non_black 数量接近）
- 图片应清晰，人脸占比较大

---

## 如果无法下载公开数据集

如果由于网络或其他原因无法下载上述数据集，可以考虑：

1. **使用合成数据**：使用 GAN 生成不同人种的人脸图片
2. **爬虫收集**：从公开图片网站收集（需遵守网站使用条款和法律法规）
3. **自己标注**：收集公开图片并手动标注（工作量较大）

---

## 联系与支持

如有数据集相关问题，请查看：
- UTKFace: https://susanqq.github.io/UTKFace/
- FairFace: https://github.com/joojs/fairface

