# UTKFace 数据导入指南

## 步骤 1: 确认 UTKFace 数据位置

首先确认你的 UTKFace 数据集在哪里。UTKFace 通常是一个包含很多图片的文件夹，每张图片的文件名格式为：
```
[age]_[gender]_[race]_[date&time].jpg
```

例如：`39_0_1_20170109150557335.jpg.chip.jpg`
- 39 = 年龄
- 0 = 性别（0=男, 1=女）
- 1 = 种族（0=White, 1=Black, 2=Asian, 3=Indian, 4=Others）
- 后面是时间戳

**你的 UTKFace 数据目录路径可能是：**
- `D:\datasets\UTKFace\`
- `D:\下载\UTKFace\`
- 或其他路径

---

## 步骤 2: 安装依赖（如果还没有）

脚本需要 `tqdm` 库来显示进度条。如果没有安装，运行：

```bash
pip install tqdm
```

---

## 步骤 3: 运行自动分类脚本

在项目根目录（`D:\c++\地址识别项目\`）运行以下命令：

### Windows PowerShell:
```powershell
cd "D:\c++\地址识别项目"
python face_race_service\scripts\prepare_utkface_data.py <你的UTKFace目录路径> face_race_service\data\dataset
```

### 示例（假设 UTKFace 在 D:\datasets\UTKFace）:
```powershell
cd "D:\c++\地址识别项目"
python face_race_service\scripts\prepare_utkface_data.py D:\datasets\UTKFace face_race_service\data\dataset
```

### 如果 UTKFace 数据在项目内的某个文件夹：
```powershell
python face_race_service\scripts\prepare_utkface_data.py ./utkface_data face_race_service\data\dataset
```

---

## 步骤 4: 验证数据导入

脚本运行完成后，检查：

```powershell
# 查看 black 类别有多少张图片
dir face_race_service\data\dataset\black | measure-object

# 查看 non_black 类别有多少张图片
dir face_race_service\data\dataset\non_black | measure-object
```

正常情况下：
- Black 类别应该有几千张图片
- Non-Black 类别应该有几万张图片（因为包含 White, Asian, Indian, Others 四个类别）

---

## 步骤 5: 开始训练

数据导入成功后，开始训练：

```powershell
python -m face_race_service.training_service.app.train_race_model
```

---

## 常见问题

### Q1: 脚本报错 "No module named 'tqdm'"
**解决：** 安装 tqdm
```bash
pip install tqdm
```

### Q2: 脚本说找不到文件
**解决：** 检查 UTKFace 目录路径是否正确，确保路径中有图片文件

### Q3: 分类后数据量太少
**解决：** 
- 确认 UTKFace 数据集完整下载
- 检查文件名格式是否正确（应该有下划线分隔的字段）

### Q4: 我想只使用部分数据（快速测试）
可以手动从 `black/` 和 `non_black/` 文件夹中选取部分图片到新的测试文件夹。

