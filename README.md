# 演示脚本说明

## camera_demo.py - 摄像头实时识别

使用电脑摄像头进行实时人脸种族识别。

**使用方法：**
```bash
python camera_demo.py
```

**功能：**
- 实时检测摄像头画面中的人脸
- 自动识别每个人脸的种族（black / non_black）
- 在画面上实时显示识别结果
- 按 Q 键退出

**界面标识：**
- 🟢 绿色框 = 黑人（black）
- 🔵 蓝色框 = 其他人种（non_black）

---

## image_demo.py - 图片识别

识别单张图片中所有人脸的种族。

**使用方法：**
```bash
# 显示结果窗口
python image_demo.py <图片路径>

# 保存结果图片
python image_demo.py <图片路径> -o <输出路径>
```

**示例：**
```bash
python image_demo.py test.jpg
python image_demo.py test.jpg -o result.jpg
```

**功能：**
- 检测图片中的所有人脸
- 对每个人脸进行种族分类
- 在图片上标注识别结果
- 输出统计信息（总人数、黑人数量等）

