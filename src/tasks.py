import concurrent.futures

from .ports import check_port

scan_tasks: dict[str, dict] = {}


def run_scan_task(scan_id: str, host: str, start_port: int, end_port: int,
                  timeout: float, max_workers: int):
    total = end_port - start_port + 1
    open_ports: list[int] = []
    scanned = 0

    scan_tasks[scan_id] = {
        "status": "running",
        "progress": 0,
        "total": total,
        "open_ports": [],
        "host": host,
    }

    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {
            executor.submit(check_port, host, p, timeout): p
            for p in range(start_port, end_port + 1)
        }
        for future in concurrent.futures.as_completed(futures):
            port, is_open = future.result()
            scanned += 1
            if is_open:
                open_ports.append(port)
            if scanned % max(1, total // 20) == 0 or scanned == total:
                scan_tasks[scan_id] = {
                    "status": "running",
                    "progress": scanned,
                    "total": total,
                    "open_ports": sorted(open_ports),
                    "host": host,
                }

    scan_tasks[scan_id] = {
        "status": "completed",
        "progress": total,
        "total": total,
        "open_ports": sorted(open_ports),
        "host": host,
    }
