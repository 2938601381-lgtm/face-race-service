# 修复 OpenCV GUI 显示问题

如果遇到错误：`The function is not implemented. Rebuild the library with Windows, GTK+ 2.x or Cocoa support`

## 解决方案 1：安装 opencv-contrib-python（推荐）

```bash
pip uninstall opencv-python
pip install opencv-contrib-python
```

这个版本包含了 GUI 支持。

## 解决方案 2：使用修改后的代码

我已经修改了 `camera_demo.py`，现在即使没有 GUI 支持也能工作：
- 会自动检测 GUI 是否可用
- 如果没有 GUI，会在终端输出识别结果
- 自动保存识别结果图片到 `outputs/` 目录

## 解决方案 3：只使用图片识别功能

如果摄像头识别有问题，可以先用图片识别功能：

```bash
python demos/image_demo.py <图片路径>
```

这个功能不依赖 GUI，可以在任何环境下运行。

## 解决方案 4：使用 API 服务

启动 API 服务，通过 HTTP 接口使用：

```bash
python -m inference_service.app.main
```

然后在浏览器访问 http://localhost:8000/docs 上传图片进行识别。


