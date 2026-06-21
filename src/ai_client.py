import json
import time

import requests

from .config import LOCAL_API_KEY, LOCAL_MODEL_NAME, LOCAL_MODEL_URL


def _headers():
    return {"Authorization": f"Bearer {LOCAL_API_KEY}", "Content-Type": "application/json"}


def _chat_completion(messages, temperature=0.5, max_tokens=4096, timeout=60):
    resp = requests.post(
        f"{LOCAL_MODEL_URL}/chat/completions",
        headers=_headers(),
        json={
            "model": LOCAL_MODEL_NAME,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
        },
        timeout=timeout,
    )
    resp.raise_for_status()
    data = resp.json()
    if "choices" in data and data["choices"]:
        return data["choices"][0].get("message", {}).get("content", ""), data
    return str(data), data


def call_model(messages, temperature=0.5, max_tokens=4096, timeout=60):
    max_retries = 3
    last_error = None
    for attempt in range(max_retries):
        try:
            content, _ = _chat_completion(messages, temperature, max_tokens, timeout)
            return content
        except requests.exceptions.Timeout:
            last_error = f"超时（第{attempt+1}次）"
            if attempt < max_retries - 1:
                time.sleep(2 * (attempt + 1))
        except requests.exceptions.ConnectionError:
            last_error = "AI 功能未配置或服务不可用，请在 .env 文件中设置 LOCAL_MODEL_URL 和 LOCAL_API_KEY"
            break
        except requests.exceptions.HTTPError as e:
            status = e.response.status_code if e.response is not None else 0
            if status >= 500 and attempt < max_retries - 1:
                last_error = f"服务端错误({status})第{attempt+1}次"
                time.sleep(2 * (attempt + 1))
                continue
            last_error = f"HTTP {status}"
            break
        except Exception as e:
            last_error = str(e)
            if attempt < max_retries - 1:
                time.sleep(2 * (attempt + 1))
    raise Exception(last_error)


def analyze_ports(host: str, probe_results: dict):
    prompt = f"""你是一名网络安全专家。请分析以下本地主机的端口扫描结果。

## 主机
{host}

## 扫描结果
{json.dumps(probe_results, indent=2, ensure_ascii=False)}

请分析：
1. 每个开放端口可能的服务类型
2. 是否存在常见的安全风险（暴露了哪些服务、是否有默认端口等）
3. 给出针对性的安全建议
4. 总结整体安全状况

回答请使用中文，简洁专业。"""

    max_retries = 3
    last_error = None
    for attempt in range(max_retries):
        try:
            content, ai_data = _chat_completion(
                [{"role": "user", "content": prompt}],
                temperature=0.3,
                max_tokens=2048,
                timeout=60,
            )
            return {"analysis": content, "raw": ai_data, "attempts": attempt + 1}
        except requests.exceptions.Timeout:
            last_error = f"连接超时（第{attempt+1}次）"
            if attempt < max_retries - 1:
                time.sleep(2 * (attempt + 1))
                continue
        except requests.exceptions.ConnectionError:
            last_error = "AI 功能未配置或服务不可用，请在 .env 文件中设置 LOCAL_MODEL_URL 和 LOCAL_API_KEY"
            break
        except requests.exceptions.HTTPError as e:
            status = e.response.status_code if e.response is not None else 0
            if status >= 500 and attempt < max_retries - 1:
                last_error = f"服务端错误({status})第{attempt+1}次"
                time.sleep(2 * (attempt + 1))
                continue
            last_error = f"HTTP {status}: {e.response.text[:200] if e.response is not None else str(e)}"
            break
        except Exception as e:
            last_error = str(e)
            if attempt < max_retries - 1:
                time.sleep(2 * (attempt + 1))
                continue
    return {"error": f"AI 分析失败（已重试{max_retries}次）: {last_error}"}


def check_model():
    if LOCAL_MODEL_URL == "http://127.0.0.1:8080/v1" and not LOCAL_API_KEY:
        return {"status": "unconfigured", "message": "AI 功能未配置，请在 .env 文件中设置 LOCAL_MODEL_URL 和 LOCAL_API_KEY"}
    try:
        resp = requests.get(f"{LOCAL_MODEL_URL}/models", headers={"Authorization": f"Bearer {LOCAL_API_KEY}"}, timeout=5)
        resp.raise_for_status()
        models = resp.json()
        model_names = [m.get("id", m.get("name", "?")) for m in models.get("data", []) if m.get("available")]
        return {"status": "ok", "models": model_names[:10], "count": len(model_names)}
    except Exception as e:
        return {"status": "error", "message": str(e)}


def chat(query: str):
    return {"answer": call_model([
        {"role": "system", "content": "你是一个有用的AI助手，请用中文简洁准确地回答。"},
        {"role": "user", "content": query}
    ], temperature=0.5, max_tokens=4096)}


def rag(context: str, query: str):
    if len(context) > 8000:
        context = context[:8000] + "\n\n[内容已截断]"
    return {"answer": call_model([
        {"role": "system", "content": "你是一个RAG检索助手。请基于以下提供的上下文内容，准确回答用户的问题。如果上下文中没有足够信息，请如实说明。"},
        {"role": "user", "content": f"## 上下文\n{context}\n\n## 问题\n{query}"}
    ], temperature=0.3, max_tokens=4096)}
