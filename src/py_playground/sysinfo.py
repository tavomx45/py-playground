# src/py_playground/sysinfo.py
from __future__ import annotations
import os
import platform
import socket
import psutil
from pathlib import Path

def bytes_to_gb(n: int) -> float:
    return round(n / (1024**3), 2)

def main() -> None:
    uname = platform.uname()
    mem = psutil.virtual_memory()
    cpu_count = psutil.cpu_count(logical=True)
    cwd = Path.cwd()

    info = {
        "user": os.getenv("USER") or os.getenv("USERNAME"),
        "hostname": socket.gethostname(),
        "os": f"{uname.system} {uname.release} ({uname.version})",
        "machine": uname.machine,
        "python": platform.python_version(),
        "cpu_cores_logical": cpu_count,
        "memory_total_gb": bytes_to_gb(mem.total),
        "memory_used_gb": bytes_to_gb(mem.used),
        "cwd": str(cwd),
        "home": str(Path.home()),
    }

    print("=== System Info ===")
    for k, v in info.items():
        print(f"{k:>20}: {v}")

if __name__ == "__main__":
    main()
