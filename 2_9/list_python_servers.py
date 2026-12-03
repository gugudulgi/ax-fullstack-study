"""실행 중인 Python 서버 목록을 출력하고, 각 서버가 어떤 프로젝트인지 주석으로 표시한다.

사용법:
    python list_python_servers.py

필요 패키지: psutil (pip install psutil)
"""

import json
import sys
import urllib.request
from pathlib import Path

import psutil

# Windows 콘솔에서 한글이 깨지지 않도록 출력 인코딩을 UTF-8로 맞춘다.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def is_python(proc: psutil.Process) -> bool:
    try:
        return proc.name().lower().startswith("python")
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        return False


def listening_ports(proc: psutil.Process) -> list[tuple[str, int]]:
    """프로세스가 LISTEN 상태로 열어둔 (주소, 포트) 목록."""
    try:
        conns = proc.net_connections(kind="inet")
    except AttributeError:  # psutil 6.0 미만
        conns = proc.connections(kind="inet")
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        return []
    return sorted(
        {(c.laddr.ip, c.laddr.port) for c in conns if c.status == psutil.CONN_LISTEN}
    )


def fetch_api_title(host: str, port: int) -> str | None:
    """FastAPI 서버라면 /openapi.json 에서 앱 제목을 읽어온다."""
    if host in ("0.0.0.0", "::"):
        host = "127.0.0.1"
    url = f"http://{host}:{port}/openapi.json"
    try:
        with urllib.request.urlopen(url, timeout=2) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        return data.get("info", {}).get("title")
    except Exception:
        return None


def describe_project(proc: psutil.Process, ports: list[tuple[str, int]]) -> str:
    """서버가 어떤 프로젝트인지 설명하는 주석 문자열을 만든다."""
    try:
        cwd = Path(proc.cwd())
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        cwd = None

    parts = []
    if cwd:
        parts.append(f"{cwd.name} 폴더")
    for host, port in ports:
        title = fetch_api_title(host, port)
        if title:
            parts.append(f'"{title}"')
            break
    if cwd and (cwd / "main.py").exists():
        parts.append("(main.py)")
    return " ".join(parts) if parts else "알 수 없는 프로젝트"


def main() -> None:
    pythons = [p for p in psutil.process_iter(["pid", "ppid", "cmdline"]) if is_python(p)]
    python_pids = {p.pid for p in pythons}

    if not pythons:
        print("실행 중인 Python 프로세스가 없습니다.")
        return

    rows = []
    for proc in pythons:
        cmdline = " ".join(proc.info["cmdline"] or [])
        ports = listening_ports(proc)
        ppid = proc.info["ppid"]

        if ports:
            comment = describe_project(proc, ports)
        elif ppid in python_pids and "multiprocessing" in cmdline:
            # uvicorn --reload 등이 띄운 워커 프로세스
            comment = f"PID {ppid} 서버의 하위(워커) 프로세스, 실제 앱 코드가 여기서 실행됨"
        else:
            # 서버가 아닌 일반 Python 프로세스는 건너뛴다.
            continue

        port_str = ", ".join(f"{h}:{p}" for h, p in ports) or "(포트 없음)"
        rows.append((proc.pid, port_str, cmdline, comment))

    if not rows:
        print("포트를 열고 있는 Python 서버가 없습니다.")
        return

    print(f"실행 중인 Python 서버: {sum(1 for r in rows if r[1] != '(포트 없음)')}개\n")
    for pid, port_str, cmdline, comment in rows:
        print(f"PID {pid:<6} | {port_str:<20} | {cmdline}")
        print(f"{'':11}# {comment}\n")


if __name__ == "__main__":
    main()
