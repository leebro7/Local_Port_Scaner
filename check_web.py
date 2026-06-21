import re
import socket
import requests
from typing import Optional


def extract_title(html: str) -> str:
    m = re.search(r"<title[^>]*>(.*?)</title>", html, re.IGNORECASE | re.DOTALL)
    return m.group(1).strip()[:100] if m else ""


def _looks_like_html(text: str) -> bool:
    """宽松判断文本是否为网页 HTML"""
    lower = text.lower()[:800]
    html_markers = ["<html", "<head", "<body", "<!doctype", "<title", "<meta", "<link", "<script"]
    return any(marker in lower for marker in html_markers)


def check_is_web(host: str, port: int, timeout: int = 3) -> dict:
    """
    检测端口是否为网页服务。
    策略（通用，不依赖端口号）：
      1. 依次尝试 http / https，只要拿到 200-399 的 HTTP 响应即视为网页；
      2. 如果返回内容像 HTML 则提取 title，否则保留原始 body 片段；
      3. 对返回非标准状态码（如 401/403）但仍返回 HTML 的服务同样识别为网页；
      4. 最后回退：发送原始 HTTP 请求行，兼容非标准实现。
    """
    headers = {
        "User-Agent": "curl/7.88.1",
        "Accept": "*/*",
    }
    result: dict = {"port": port, "is_web": False}

    for scheme in ("http", "https"):
        try:
            url = f"{scheme}://{host}:{port}/"
            resp = requests.get(
                url,
                timeout=timeout,
                headers=headers,
                allow_redirects=True,
                verify=(scheme != "https"),
            )
            body = resp.text[:600]
            ct = resp.headers.get("Content-Type", "")

            # 任何 HTTP 响应都可能是网页（包括 401/403 等）
            if 200 <= resp.status_code < 500:
                is_html = _looks_like_html(body) or "text/html" in ct
                result.update({
                    "is_web": True,
                    "scheme": scheme,
                    "status_code": resp.status_code,
                    "content_type": ct,
                    "server": resp.headers.get("Server", ""),
                    "title": extract_title(body) if is_html else "",
                    "body_preview": body,
                })
                return result
        except requests.exceptions.Timeout:
            continue
        except requests.exceptions.ConnectionError:
            continue
        except Exception:
            continue

    # 回退：发送原始 HTTP 请求，兼容不按标准实现的端口
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(min(timeout, 3))
        sock.connect((host, port))
        req = f"GET / HTTP/1.1\r\nHost: {host}\r\nUser-Agent: curl/7.88.1\r\nAccept: */*\r\nConnection: close\r\n\r\n"
        sock.sendall(req.encode("utf-8", errors="ignore"))
        data = sock.recv(4096)
        sock.close()
        text = data.decode("utf-8", errors="ignore")
        if text.startswith("HTTP/"):
            status_line = text.split("\r\n")[0]
            m = re.search(r"HTTP/\d\.\d\s+(\d{3})", status_line)
            code = int(m.group(1)) if m else 0
            if 200 <= code < 500:
                body = text.split("\r\n\r\n", 1)[-1][:600] if "\r\n\r\n" in text else text[:600]
                result.update({
                    "is_web": True,
                    "scheme": "http",
                    "status_code": code,
                    "body_preview": body,
                })
                return result
    except Exception:
        pass

    # 非 HTTP 服务，尝试读取 banner
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(min(timeout, 2))
        sock.connect((host, port))
        banner = sock.recv(1024).decode("utf-8", errors="ignore").strip()
        sock.close()
        if banner:
            result["banner"] = banner[:200]
    except Exception:
        pass

    result["error"] = "非 HTTP/HTTPS 服务"
    return result


if __name__ == "__main__":
    import sys
    if len(sys.argv) < 3:
        print("用法: python check_web.py <host> <port> [timeout]")
        sys.exit(1)
    h, p = sys.argv[1], int(sys.argv[2])
    t = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    r = check_is_web(h, p, t)
    print(r)
