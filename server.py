#!/usr/bin/env python3
"""
本地端口扫描器
- 扫描本地端口（默认 200-10000）
- 对 HTTP 端口进行网页探测
- 调用本地 AI 模型分析结果
"""

import sys
from os import path as ospath

_lib_path = ospath.abspath(ospath.join(ospath.dirname(__file__), "pylibs"))
print(f"lib path: {_lib_path}")
if _lib_path not in sys.path:
    sys.path.insert(0, _lib_path)

from src.config import LOCAL_MODEL_URL
from src.web.app import app


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    print(f"🔍 PortScanner 启动: http://0.0.0.0:{port}")
    print(f"🤖 本地模型: {LOCAL_MODEL_URL}")
    print("📡 按 Ctrl+C 停止")
    app.run(host="0.0.0.0", port=port, debug=False, threaded=True)
