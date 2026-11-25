import subprocess
import time
import sys
import os

os.chdir(r"c:\Users\ICT01\Desktop\2_1\backend")

# uvicorn 프로세스 시작
proc = subprocess.Popen(
    [sys.executable, "-m", "uvicorn", "app.main:app", "--host", "127.0.0.1", "--port", "8000"],
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True,
)

# 서버 시작 대기
time.sleep(4)

# 서버가 포트 8000에서 리스닝 중인지 확인
try:
    import urllib.request
    resp = urllib.request.urlopen("http://127.0.0.1:8000/", timeout=5)
    body = resp.read().decode()
    result = f"Status: {resp.status}\nBody: {body}"
except Exception as e:
    result = f"Error: {e}"

# 서버 종료
proc.terminate()
proc.wait()

# 결과를 파일에 기록
with open("test_result.txt", "w", encoding="utf-8") as f:
    f.write(result)

print(result)