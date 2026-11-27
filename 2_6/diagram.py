"""웹서버 / WAS(FastAPI) 아키텍처 도면 생성 — Mermaid"""

import shutil
import subprocess
from pathlib import Path

DIAGRAM = """flowchart LR
    B["브라우저"]
    DNS["DNS 서버"]
    CDN["CDN<br/>이미지 · JS · CSS 캐시"]

    B -->|"① techfree.co.kr 의 IP?"| DNS
    DNS -->|"② IP 203.0.113.10"| B
    B -->|"정적 파일"| CDN
    B -->|"③ HTTPS 203.0.113.10:443"| FW

    subgraph VPC["VPC 10.0.0.0/16"]
        FW{{"방화벽 · 보안그룹<br/>80 / 443 허용"}}

        subgraph PUB["Public 서브넷 10.0.1.0/24"]
            WEB["웹서버 Nginx<br/>공인 IP 203.0.113.10<br/>사설 IP 10.0.1.10"]
        end

        subgraph PRI["Private 서브넷 10.0.2.0/24"]
            subgraph WAS["WAS · FastAPI — uvicorn :8000 · 10.0.2.20"]
                direction TB
                PY1["main.py<br/>app = FastAPI()"]
                PY2["routers/orders.py<br/>@app.get('/orders')"]
                PY3["services.py<br/>비즈니스 로직"]
                PY4["models.py<br/>SQLAlchemy ORM"]
                PY1 --> PY2 --> PY3 --> PY4
            end
            DB[("DB PostgreSQL<br/>:5432 · 10.0.2.30")]
        end

        FW --> WEB
        WEB -->|"/api/* 리버스 프록시"| PY1
        PY4 --> DB
    end

    CDN -.->|"캐시 없을 때 원본 요청"| WEB

    classDef client fill:#F1EFE8,stroke:#5F5E5A,color:#2C2C2A
    classDef edge fill:#EEEDFE,stroke:#534AB7,color:#26215C
    classDef web fill:#E1F5EE,stroke:#0F6E56,color:#04342C
    classDef py fill:#E6F1FB,stroke:#185FA5,color:#042C53
    classDef fw fill:#FCEBEB,stroke:#A32D2D,color:#501313
    classDef db fill:#FAEEDA,stroke:#854F0B,color:#412402
    class B client
    class DNS,CDN edge
    class WEB web
    class PY1,PY2,PY3,PY4 py
    class FW fw
    class DB db
    style VPC fill:#FAFAF7,stroke:#888780,stroke-dasharray:6 4
    style PUB fill:#EAF3DE,stroke:#3B6D11
    style PRI fill:#FBEAF0,stroke:#993556
    style WAS fill:#FFFFFF,stroke:#185FA5
"""

HTML = """<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><title>Web Architecture</title></head>
<body style="margin:40px;font-family:sans-serif">
<pre class="mermaid">{diagram}</pre>
<script type="module">
import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";
mermaid.initialize({{ startOnLoad: true }});
</script></body></html>"""


def main() -> None:
    out = Path("out")
    out.mkdir(exist_ok=True)
    mmd = out / "web_architecture.mmd"
    mmd.write_text(DIAGRAM, encoding="utf-8")
    (out / "web_architecture.html").write_text(HTML.format(diagram=DIAGRAM), encoding="utf-8")

    # mermaid-cli 설치 시 PNG/SVG 도 생성: npm i -g @mermaid-js/mermaid-cli
    if shutil.which("mmdc"):
        for ext in ("png", "svg"):
            subprocess.run(
                ["mmdc", "-i", str(mmd), "-o", str(out / f"web_architecture.{ext}"),
                 "-b", "white", "-s", "2"],
                check=True,
            )
    print(f"생성 완료 → {out.resolve()}")


if __name__ == "__main__":
    main()