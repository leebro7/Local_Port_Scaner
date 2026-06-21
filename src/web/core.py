import socket
import concurrent.futures
from typing import List, Tuple
from ..config import SCAN_TIMEOUT, MAX_WORKERS, PORT_START, PORT_END


def _probe_port(host: str, port: int) -> Tuple[int, bool]:
    """尝试连接单个端口，返回 (port, is_open)。"""
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(SCAN_TIMEOUT)
    try:
        s.connect((host, port))
        return port, True
    except Exception:
        return port, False
    finally:
        s.close()


def scan_ports(host: str, ports: List[int] = None) -> List[int]:
    """多线程扫描端口，返回打开的端口列表（已排序）。"""
    if ports is None:
        ports = list(range(PORT_START, PORT_END + 1))
    open_ports: List[int] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
        futures = [pool.submit(_probe_port, host, p) for p in ports]
        for fut in concurrent.futures.as_completed(futures):
            port, is_open = fut.result()
            if is_open:
                open_ports.append(port)
    return sorted(open_ports)

