from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from app.core.config import settings
from app.api.routers import users
import os
import time
import psutil
from datetime import datetime

app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG,
)

# 정적 파일 서빙
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# 라우터 등록
app.include_router(users.router, prefix="/api/users", tags=["users"])

# 서버 시작 시간
START_TIME = time.time()

# 요청 통계
request_stats = {
    "total_requests": 0,
    "response_times": [],
}

# 미들웨어: 요청 통계 수집
@app.middleware("http")
async def track_requests(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = (time.time() - start_time) * 1000
    request_stats["total_requests"] += 1
    request_stats["response_times"].append(process_time)
    # 최근 100개만 유지
    if len(request_stats["response_times"]) > 100:
        request_stats["response_times"] = request_stats["response_times"][-100:]
    response.headers["X-Process-Time"] = str(process_time)
    return response


@app.get("/")
async def root():
    return FileResponse("app/static/index.html")


@app.get("/dashboard")
async def dashboard():
    return FileResponse("app/static/dashboard.html")


@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.get("/api/metrics")
async def metrics():
    cpu_percent = psutil.cpu_percent(interval=0.1)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage('/')
    uptime_seconds = time.time() - START_TIME
    uptime_str = f"{int(uptime_seconds // 3600)}시간 {int((uptime_seconds % 3600) // 60)}분 {int(uptime_seconds % 60)}초"
    
    response_times = request_stats["response_times"]
    avg_response = sum(response_times) / len(response_times) if response_times else 0
    
    return {
        "cpu_percent": round(cpu_percent, 1),
        "memory_percent": round(memory.percent, 1),
        "memory_used_gb": round(memory.used / (1024**3), 2),
        "memory_total_gb": round(memory.total / (1024**3), 2),
        "disk_percent": round(disk.percent, 1),
        "disk_used_gb": round(disk.used / (1024**3), 2),
        "disk_total_gb": round(disk.total / (1024**3), 2),
        "uptime": uptime_str,
        "total_requests": request_stats["total_requests"],
        "avg_response_ms": round(avg_response, 2),
        "active_connections": len(response_times),
        "server_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }