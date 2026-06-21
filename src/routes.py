import concurrent.futures
import json
import threading
import uuid

import requests
from flask import Blueprint, Response, jsonify, request

from .ai_client import analyze_ports, chat, check_model, rag
from .config import (
    LOCAL_MODEL_URL,
    MAX_WORKERS as MAX_WORKERS_DEFAULT,
    PORT_END as PORT_END_DEFAULT,
    PORT_START as PORT_START_DEFAULT,
    QUICK_LINKS,
    SCAN_TIMEOUT as SCAN_TIMEOUT_DEFAULT,
    SEARCH_ENGINES,
    SITE_NAME,
)
from .ports import identify_special_ports, probe_port_info
from .tasks import run_scan_task, scan_tasks

api = Blueprint("api", __name__)


@api.route("/public-ip")
def public_ip():
    try:
        r = requests.get("http://ip.sb", timeout=5)
        return jsonify({"ip": r.text.strip()})
    except Exception as e:
        return jsonify({"error": str(e)})


@api.route("/config/public")
def config_public():
    return jsonify({"site_name": SITE_NAME})


@api.route("/quick-links")
def quick_links():
    return jsonify({"links": QUICK_LINKS})


@api.route("/search-engines")
def search_engines():
    return jsonify({"engines": SEARCH_ENGINES})


@api.route("/scan/start", methods=["POST"])
def scan_start():
    data = request.get_json(force=True) or {}
    host = data.get("host", "127.0.0.1")
    start_port = int(data.get("start_port", PORT_START_DEFAULT))
    end_port = int(data.get("end_port", PORT_END_DEFAULT))
    timeout = float(data.get("timeout", SCAN_TIMEOUT_DEFAULT))
    max_workers = int(data.get("max_workers", MAX_WORKERS_DEFAULT))

    if start_port < 1 or end_port > 65535 or start_port > end_port:
        return jsonify({"error": "端口范围无效（1-65535）"}), 400
    if end_port - start_port > 65534:
        return jsonify({"error": "单次扫描最多 65534 个端口"}), 400

    scan_id = uuid.uuid4().hex[:12]
    t = threading.Thread(
        target=run_scan_task,
        args=(scan_id, host, start_port, end_port, timeout, max_workers),
        daemon=True,
    )
    t.start()

    return jsonify({"scan_id": scan_id, "total": end_port - start_port + 1})


@api.route("/scan/<scan_id>/status")
def scan_status(scan_id: str):
    task = scan_tasks.get(scan_id)
    if not task:
        return jsonify({"error": "扫描任务不存在"}), 404
    return jsonify(task)


@api.route("/probe", methods=["POST"])
def probe():
    data = request.get_json(force=True) or {}
    host = data.get("host", "127.0.0.1")
    ports = [int(p) for p in data.get("ports", [])]
    timeout = float(data.get("timeout", 3))

    special_map, special_source = identify_special_ports(host, ports) if ports else ({}, {})
    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=min(20, len(ports) or 1)) as executor:
        futures = {executor.submit(probe_port_info, host, p, timeout): p for p in ports}
        for future in concurrent.futures.as_completed(futures):
            port_str, info = future.result()
            port = int(port_str)
            if port in special_map:
                src = special_source.get(port)
                if src == "nmap":
                    info.setdefault("nmap_service", special_map[port])
                else:
                    info.setdefault("theport_service", special_map[port])
                info.setdefault("special", True)
            results[str(port)] = info

    return jsonify({str(p): results.get(str(p), {}) for p in sorted(int(k) for k in results)})


@api.route("/probe/stream", methods=["POST"])
def probe_stream():
    data = request.get_json(force=True) or {}
    host = data.get("host", "127.0.0.1")
    ports = [int(p) for p in data.get("ports", [])]
    timeout = float(data.get("timeout", 3))

    def stream():
        special_map, special_source = identify_special_ports(host, ports) if ports else ({}, {})
        with concurrent.futures.ThreadPoolExecutor(max_workers=min(20, len(ports) or 1)) as executor:
            futures = {executor.submit(probe_port_info, host, p, timeout): p for p in ports}
            for future in concurrent.futures.as_completed(futures):
                port_str, info = future.result()
                port = int(port_str)
                if port in special_map:
                    src = special_source.get(port)
                    if src == "nmap":
                        info.setdefault("nmap_service", special_map[port])
                    else:
                        info.setdefault("theport_service", special_map[port])
                    info.setdefault("special", True)
                yield f"data: {json.dumps({port_str: info})}\n\n"
        yield "event: end\ndata: done\n\n"

    return Response(stream(), mimetype="text/event-stream")


@api.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json(force=True) or {}
    host = data.get("host", "127.0.0.1")
    probe_results = data.get("probe_results", {})
    result = analyze_ports(host, probe_results)
    status = 502 if "error" in result else 200
    return jsonify(result), status


@api.route("/model/check")
def model_check():
    return jsonify(check_model())


@api.route("/chat", methods=["POST"])
def chat_route():
    data = request.get_json(force=True) or {}
    query = data.get("query", "").strip()
    if not query:
        return jsonify({"error": "请输入问题"}), 400
    try:
        return jsonify(chat(query))
    except Exception as e:
        return jsonify({"error": str(e)}), 502


@api.route("/rag", methods=["POST"])
def rag_route():
    data = request.get_json(force=True) or {}
    context = data.get("context", "").strip()
    query = data.get("query", "").strip()
    if not context or not query:
        return jsonify({"error": "请提供上下文内容和问题"}), 400
    try:
        return jsonify(rag(context, query))
    except Exception as e:
        return jsonify({"error": str(e)}), 502
