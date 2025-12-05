@echo off
chcp 65001 >nul
echo ========================================
echo 项目链接快速访问
echo ========================================
echo.

echo 正在打开项目链接...
echo.

echo [1] API 文档 (Swagger UI)
start http://localhost:8000/docs
timeout /t 1 /nobreak >nul

echo [2] API 健康检查
start http://localhost:8000/api/v1/face/health
timeout /t 1 /nobreak >nul

echo [3] 项目根路径
start http://localhost:8000/
timeout /t 1 /nobreak >nul

echo.
echo ========================================
echo 所有链接已打开！
echo ========================================
echo.
echo 提示：
echo   - 确保 API 服务已启动：python -m inference_service.app.main
echo   - 如果服务未启动，链接可能无法访问
echo.
pause

