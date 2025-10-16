#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简单的HTTP图片服务器
用于通过端口号访问本地图片文件
"""

import http.server
import socketserver
import os
import sys
from urllib.parse import urlparse

class ImageHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        """处理GET请求"""
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        # 如果请求根路径，显示可用图片
        if path == '/' or path == '':
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            
            html_content = """
            <!DOCTYPE html>
            <html lang="zh-CN">
            <head>
                <meta charset="UTF-8">
                <meta name="viewport" content="width=device-width, initial-scale=1.0">
                <title>图片服务器</title>
                <style>
                    body {
                        font-family: Arial, sans-serif;
                        max-width: 800px;
                        margin: 0 auto;
                        padding: 20px;
                        background-color: #f5f5f5;
                    }
                    .container {
                        background-color: white;
                        padding: 30px;
                        border-radius: 10px;
                        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
                    }
                    h1 {
                        color: #333;
                        text-align: center;
                    }
                    .image-link {
                        display: block;
                        margin: 20px 0;
                        padding: 15px;
                        background-color: #e8f4fd;
                        border-radius: 5px;
                        text-decoration: none;
                        color: #0066cc;
                        font-weight: bold;
                    }
                    .image-link:hover {
                        background-color: #d1e7dd;
                    }
                </style>
            </head>
            <body>
                <div class="container">
                    <h1>🖼️ 图片服务器</h1>
                    <p>可用的图片文件：</p>
                    <a href="/Image_1757000286202.jpg" class="image-link">
                        📷 Image_1757000286202.jpg
                    </a>
                    <p><small>点击上方链接查看图片</small></p>
                </div>
            </body>
            </html>
            """
            self.wfile.write(html_content.encode('utf-8'))
            return
        
        # 处理图片请求
        if path.startswith('/'):
            path = path[1:]  # 移除开头的斜杠
        
        # 检查文件是否存在
        if os.path.exists(path) and os.path.isfile(path):
            # 根据文件扩展名设置正确的Content-Type
            if path.lower().endswith(('.jpg', '.jpeg')):
                self.send_response(200)
                self.send_header('Content-type', 'image/jpeg')
                self.end_headers()
            elif path.lower().endswith('.png'):
                self.send_response(200)
                self.send_header('Content-type', 'image/png')
                self.end_headers()
            elif path.lower().endswith('.gif'):
                self.send_response(200)
                self.send_header('Content-type', 'image/gif')
                self.end_headers()
            else:
                # 其他文件类型，使用默认处理
                super().do_GET()
                return
            
            # 读取并发送文件内容
            try:
                with open(path, 'rb') as f:
                    self.wfile.write(f.read())
            except Exception as e:
                self.send_error(500, f"读取文件错误: {str(e)}")
        else:
            self.send_error(404, "文件未找到")

def start_server(host="0.0.0.0", port=5000):
    """启动HTTP服务器"""
    try:
        with socketserver.TCPServer((host, port), ImageHandler) as httpd:
            print(f"🚀 图片服务器已启动!")
            print(f"📡 服务器地址: http://{host}:{port}")
            print(f"🖼️  图片链接: http://{host}:{port}/Image_1757000286202.jpg")
            print(f"🌐 网页界面: http://{host}:{port}/")
            print(f"🔗 本地访问: http://localhost:{port}/Image_1757000286202.jpg")
            print(f"⏹️  按 Ctrl+C 停止服务器")
            print("-" * 50)
            
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n👋 服务器已停止")
    except OSError as e:
        if e.errno == 10048:  # Windows端口被占用错误
            print(f"❌ 端口 {port} 已被占用，请尝试其他端口")
            print(f"💡 您可以运行: python image_server.py {port + 1}")
        else:
            print(f"❌ 启动服务器时出错: {e}")

if __name__ == "__main__":
    # 检查图片文件是否存在
    image_file = "Image_1757000286202.jpg"
    if not os.path.exists(image_file):
        print(f"❌ 错误: 找不到图片文件 '{image_file}'")
        print("请确保图片文件在当前目录中")
        sys.exit(1)
    
    # 获取主机和端口号（默认为0.0.0.0:5000）
    host = "0.0.0.0"
    port = 5000
    
    if len(sys.argv) > 1:
        try:
            port = int(sys.argv[1])
        except ValueError:
            print("❌ 错误: 端口号必须是数字")
            sys.exit(1)
    
    if len(sys.argv) > 2:
        host = sys.argv[2]
    
    start_server(host, port)
