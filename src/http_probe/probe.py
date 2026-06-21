import re
import threading

import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def _looks_like_html(text: str) -> bool:
    lower = text.lower()[:800]
    return any(m in lower for m in ["<html", "<head", "<body", "<!doctype", "<title", "<meta", "<link", "<script"])


def extract_title(html: str) -> str:
    m = re.search(r'<title[^>]*>(.*?)</title>', html, re.IGNORECASE | re.DOTALL)
    return m.group(1).strip() if m else "（无标题）"


def _get_with_deadline(url: str, connect_timeout: float, read_timeout: float, hard_deadline: float):
    """HTTP GET with an absolute hard deadline.

    Uses a background thread so the request is forcibly aborted
    even if the server keeps the connection open indefinitely.
    """
    result = {"resp": None, "error": None}

    def _worker():
        try:
            result["resp"] = requests.get(
                url,
                timeout=(connect_timeout, read_timeout),
                headers={"User-Agent": "Mozilla/5.0 (compatible; PortScanner/1.0)"},
                allow_redirects=True,
                verify=False,
            )
        except Exception as e:
            result["error"] = e

    worker = threading.Thread(target=_worker, daemon=True)
    worker.start()
    worker.join(timeout=hard_deadline)
    if worker.is_alive():
        raise requests.exceptions.Timeout(f"hard deadline {hard_deadline}s exceeded")
    if result["error"]:
        raise result["error"]
    return result["resp"]


def probe_http(host: str, port: int, timeout: float = 3) -> dict:
    result = {"port": port, "is_web": False}
    connect_t = min(timeout, 2)
    read_t = timeout
    hard_t = timeout + 1

    for scheme in ("http", "https"):
        try:
            url = f"{scheme}://{host}:{port}/"
            resp = _get_with_deadline(url, connect_t, read_t, hard_t)
            is_html = _looks_like_html(resp.text) or "text/html" in resp.headers.get("Content-Type", "")
            if 200 <= resp.status_code < 500:
                result.update({
                    "is_web": True,
                    "status_code": resp.status_code,
                    "content_type": resp.headers.get("Content-Type", ""),
                    "server": resp.headers.get("Server", ""),
                    "title": extract_title(resp.text) if is_html else "",
                    "body_preview": resp.text[:600],
                    "headers": dict(resp.headers),
                    "scheme": scheme,
                })
                return result
        except requests.exceptions.Timeout:
            continue
        except requests.exceptions.ConnectionError:
            continue
        except Exception:
            continue
    return result
