import socket
import time

import requests

from .http_probe.probe import probe_http

try:
    import nmap
    NMAP_AVAILABLE = True
except Exception:
    NMAP_AVAILABLE = False

try:
    import theport
    THEPORT_AVAILABLE = True
except Exception:
    THEPORT_AVAILABLE = False


_POPULAR_SERVICES = (
    21, 22, 23, 25, 53, 80, 110, 143, 443, 445, 993, 995,
    3306, 3389, 5432, 6379, 8080, 8443,
    27017, 5000, 3000, 9090, 5601, 9200
)


def check_port(host: str, port: int, timeout: float) -> tuple[int, bool]:
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((host, port))
        sock.close()
        return port, result == 0
    except Exception:
        return port, False


def _parse_special_from_nmap_xml(xml_text: str):
    try:
        import xml.etree.ElementTree as ET
        root = ET.fromstring(xml_text)
        specials = {}
        for host in root.findall(".//host"):
            for port in host.findall(".//ports/port"):
                port_num = port.get("portid")
                if not port_num:
                    continue
                state = port.find("state")
                if state is None or state.get("state") != "open":
                    continue
                svc = port.find("service")
                if svc is None:
                    continue
                name = svc.get("name") or ""
                product = svc.get("product") or ""
                version = svc.get("version") or ""
                infos = []
                if name:
                    infos.append(name)
                if product:
                    infos.append(product)
                if version:
                    infos.append(version)
                if infos:
                    specials[int(port_num)] = " | ".join(infos)
        return specials
    except Exception:
        return {}


def _probe_special_ports_nmap(host: str, ports):
    if not NMAP_AVAILABLE:
        return {}
    try:
        nm = nmap.PortScanner()
        port_str = ",".join(str(p) for p in ports)
        nm.scan(host, port_str, arguments="-sV -T4")
        xml_text = nm.get_nmap_last_output() or ""
        if xml_text:
            return _parse_special_from_nmap_xml(xml_text)
    except Exception:
        pass
    return {}


def identify_special_ports(host: str, ports):
    specials = {}
    sources = {}
    if not ports:
        return specials, sources
    nmap_specials = _probe_special_ports_nmap(host, ports)
    if nmap_specials:
        specials.update(nmap_specials)
        for p in nmap_specials:
            sources[p] = "nmap"
        rest = [p for p in ports if p not in specials]
    else:
        rest = list(ports)
        specials = {}
        sources = {}
    if rest:
        for p in rest:
            for proto_fn in (_try_ssh, _try_postgres, _try_mysql, _try_redis, _try_rdp, _try_mssql, _try_mongodb, _try_elastic, _try_vnc):
                try:
                    result = proto_fn(host, p)
                    if result:
                        specials[p] = result.get("protocol", "Unknown")
                        sources[p] = "proto"
                        break
                except Exception:
                    pass
        if THEPORT_AVAILABLE:
            for p in rest:
                if p not in specials:
                    try:
                        svc = theport.identify_service(p)
                        if svc and svc != "Unknown Service":
                            specials[p] = svc
                            sources[p] = "theport"
                    except Exception:
                        pass
    return specials, sources


def get_service_name(port: int) -> str:
    common = {
        21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP",
        53: "DNS", 80: "HTTP", 110: "POP3", 143: "IMAP",
        443: "HTTPS", 445: "SMB", 993: "IMAPS", 995: "POP3S",
        1433: "MSSQL", 1521: "Oracle", 2049: "NFS",
        3306: "MySQL", 3389: "RDP", 5432: "PostgreSQL",
        6379: "Redis", 8080: "HTTP-Proxy", 8443: "HTTPS-Alt",
        27017: "MongoDB", 5000: "Flask/Node Dev", 3000: "Node/Grafana",
        9090: "Prometheus", 5601: "Kibana", 9200: "Elasticsearch",
    }
    return common.get(port, "未知")


def probe_banner(host: str, port: int, timeout: float = 2) -> str:
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        sock.connect((host, port))
        banner = sock.recv(1024).decode("utf-8", errors="ignore").strip()
        sock.close()
        return banner[:200] if banner else ""
    except Exception:
        return ""


def _try_ssh(host: str, port: int, timeout: float = 3) -> dict | None:
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        sock.connect((host, port))
        banner = sock.recv(1024).decode("utf-8", errors="ignore").strip()
        sock.close()
        if banner.startswith("SSH-"):
            return {"protocol": "SSH", "banner": banner[:200], "version": banner.split(" ")[0] if " " in banner else banner}
    except Exception:
        pass
    return None


def _try_postgres(host: str, port: int, timeout: float = 5) -> dict | None:
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        sock.connect((host, port))
        startup = b"\x00\x00\x00\x08\x04\xd2\x16\x2f"
        sock.sendall(startup)
        data = sock.recv(1024)
        sock.close()
        if data and (b"PostgreSQL" in data or b"R" in data):
            text = data.decode("utf-8", errors="ignore")
            return {"protocol": "PostgreSQL", "banner": text[:200]}
    except Exception:
        pass
    return None


def _try_mysql(host: str, port: int, timeout: float = 5) -> dict | None:
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        sock.connect((host, port))
        greeting = sock.recv(1024)
        sock.close()
        if greeting and len(greeting) > 4:
            text = greeting.decode("utf-8", errors="ignore", replace=True)
            text = "".join(c if 32 <= ord(c) < 127 else " " for c in text).strip()
            return {"protocol": "MySQL", "banner": text[:200]}
    except Exception:
        pass
    return None


def _try_redis(host: str, port: int, timeout: float = 3) -> dict | None:
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        sock.connect((host, port))
        sock.sendall(b"PING\r\n")
        resp = sock.recv(1024).decode("utf-8", errors="ignore").strip()
        sock.close()
        if resp.startswith("+PONG") or b"+PONG" in resp.encode():
            return {"protocol": "Redis", "banner": "Server responded to PING"}
    except Exception:
        pass
    return None


def _try_rdp(host: str, port: int, timeout: float = 5) -> dict | None:
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        sock.connect((host, port))
        time.sleep(0.3)
        initial = sock.recv(1024)
        sock.close()
        if len(initial) > 3:
            hex_data = initial.hex()[:40]
            return {"protocol": "RDP", "banner": f"Responded {len(initial)} bytes: {hex_data}..."}
    except Exception:
        pass
    return None


def _try_mssql(host: str, port: int, timeout: float = 5) -> dict | None:
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        sock.connect((host, port))
        prelogin = b"\x00\x00\x00\x12\x10\x00\x00\x3a\x00\x00\x00\x00\x00"
        sock.sendall(prelogin)
        resp = sock.recv(1024)
        sock.close()
        if resp and len(resp) > 8:
            return {"protocol": "MSSQL", "banner": f"TDS responded ({len(resp)} bytes)"}
    except Exception:
        pass
    return None


def _try_mongodb(host: str, port: int, timeout: float = 5) -> dict | None:
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        sock.connect((host, port))
        msg = b"\x3f\x00\x00\x00\xd4\x07\x00\x00\xff\xff\xff\xff" \
              b"\xd3\x07\x00\x00\x00\x00\x00\x00\x00\x00"
        sock.sendall(msg)
        resp = sock.recv(1024)
        sock.close()
        if resp and len(resp) > 4:
            return {"protocol": "MongoDB", "banner": f"Responded ({len(resp)} bytes)"}
    except Exception:
        pass
    return None


def _try_elastic(host: str, port: int, timeout: float = 5) -> dict | None:
    try:
        url = f"http://{host}:{port}/"
        resp = requests.get(url, timeout=timeout, headers={"User-Agent": "PortScanner/1.0"})
        if resp.status_code == 200:
            try:
                body = resp.json()
                cluster = body.get("name", "unknown")
                version = body.get("version", {}).get("number", "?")
                return {"protocol": "Elasticsearch", "banner": f"Cluster: {cluster}, Version: {version}"}
            except Exception:
                pass
    except Exception:
        pass
    return None


def _try_vnc(host: str, port: int, timeout: float = 5) -> dict | None:
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        sock.connect((host, port))
        proto_version = sock.recv(12).decode("utf-8", errors="ignore")
        sock.close()
        if proto_version.startswith("RFB"):
            return {"protocol": "VNC", "banner": proto_version.strip()}
    except Exception:
        pass
    return None


def _detect_protocol(host: str, port: int, timeout: float):
    if port == 22:
        return _try_ssh(host, port, timeout)
    if port == 3389 or port == 5938:
        return _try_rdp(host, port, timeout)
    if port in (5900, 5901, 5902):
        return _try_vnc(host, port, timeout)
    if port == 5432:
        return _try_postgres(host, port, timeout)
    if port == 3306:
        return _try_mysql(host, port, timeout)
    if port == 6379:
        return _try_redis(host, port, timeout)
    if port == 1433:
        return _try_mssql(host, port, timeout)
    if port == 27017:
        return _try_mongodb(host, port, timeout)
    if port in (9200, 9300):
        return _try_elastic(host, port, timeout)
    return None


def probe_port_info(host: str, port: int, timeout: float) -> tuple[str, dict]:
    port = int(port)
    info: dict = {"service_guess": get_service_name(port)}
    detected = _detect_protocol(host, port, timeout)
    if detected:
        info.update(detected)
    web = probe_http(host, port, timeout)
    if web.get("is_web"):
        info.update(web)
    if not info.get("protocol") and not info.get("is_web") and not info.get("banner"):
        banner = probe_banner(host, port, 1.5)
        if banner:
            info["banner"] = banner
    info["port"] = port
    return str(port), info
