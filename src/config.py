import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / ".env"
if ENV_PATH.exists():
    load_dotenv(dotenv_path=ENV_PATH)

LOCAL_MODEL_URL = os.getenv("LOCAL_MODEL_URL", "http://127.0.0.1:8080/v1")
LOCAL_MODEL_NAME = os.getenv("LOCAL_MODEL_NAME", "auto")
LOCAL_API_KEY = os.getenv("LOCAL_API_KEY", "")

SCAN_TIMEOUT = float(os.getenv("SCAN_TIMEOUT", "0.3"))
MAX_WORKERS = int(os.getenv("MAX_WORKERS", "500"))
PORT_START = int(os.getenv("PORT_START", "200"))
PORT_END = int(os.getenv("PORT_END", "65535"))
SITE_NAME = os.getenv("SITE_NAME", "NavHome")

def _load_quick_links():
    yaml_path = BASE_DIR / "quick_links.yaml"
    default_links = [
        {"name": "DeepSeek", "url": "https://chat.deepseek.com", "emoji": "🤖"},
        {"name": "Z.AI", "url": "https://z.ai", "emoji": "🧠"},
        {"name": "ChatGPT", "url": "https://chatgpt.com", "emoji": "💬"},
        {"name": "Nodeloc", "url": "https://nodeloc.com", "emoji": "🌐"},
    ]
    if not yaml_path.exists():
        return default_links
    try:
        import yaml
        with open(yaml_path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
        if isinstance(data, list) and data:
            return data
    except Exception:
        pass
    return default_links


def _load_search_engines():
    yaml_path = BASE_DIR / "search_engines.yaml"
    default_engines = [
        {"name": "Google", "url": "https://www.google.com/search?q="},
        {"name": "Bing", "url": "https://www.bing.com/search?q="},
        {"name": "百度", "url": "https://www.baidu.com/s?wd="},
        {"name": "DuckDuckGo", "url": "https://duckduckgo.com/?q="},
    ]
    if not yaml_path.exists():
        return default_engines
    try:
        import yaml
        with open(yaml_path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
        if isinstance(data, list) and data:
            return data
    except Exception:
        pass
    return default_engines


QUICK_LINKS = _load_quick_links()
SEARCH_ENGINES = _load_search_engines()
