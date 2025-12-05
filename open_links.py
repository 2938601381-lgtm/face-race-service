"""
快速打开项目相关链接的脚本
"""
import webbrowser
import time
import sys

def get_local_ip():
    """获取本机 IP 地址"""
    import socket
    try:
        # 连接一个外部地址来获取本机 IP
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "localhost"

def open_links():
    """打开项目相关链接"""
    local_ip = get_local_ip()
    
    links = {
        "API 文档 (Swagger UI)": f"http://localhost:8000/docs",
        "API 健康检查": f"http://localhost:8000/api/v1/face/health",
        "项目根路径": f"http://localhost:8000/",
        "局域网访问（其他设备）": f"http://{local_ip}:8000/docs",
    }
    
    print("=" * 50)
    print("项目链接快速访问")
    print("=" * 50)
    print(f"\n本机 IP 地址: {local_ip}\n")
    print("正在打开以下链接：\n")
    
    for name, url in links.items():
        print(f"  ✓ {name}")
        print(f"    {url}\n")
        webbrowser.open(url)
        time.sleep(0.3)
    
    print("=" * 50)
    print("所有链接已打开！")
    print("=" * 50)
    print("\n提示：")
    print("  - 确保 API 服务已启动：python -m inference_service.app.main")
    print("  - 如果服务未启动，链接可能无法打开")

if __name__ == "__main__":
    try:
        open_links()
    except KeyboardInterrupt:
        print("\n\n已取消")
        sys.exit(0)

