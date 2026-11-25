# 백엔드 서버 시작 및 테스트 스크립트
Set-Location "c:\Users\ICT01\Desktop\2_1\backend"

# uvicorn 서버를 백그라운드로 시작
$proc = Start-Process python -ArgumentList "-m uvicorn app.main:app --host 127.0.0.1 --port 8000" -WorkingDirectory "c:\Users\ICT01\Desktop\2_1\backend" -WindowStyle Hidden -PassThru

# 서버 시작 대기
Start-Sleep -Seconds 5

# API 테스트
try {
    $response = Invoke-WebRequest -Uri "http://127.0.0.1:8000/" -Method Get -TimeoutSec 10
    $result = "Status: $($response.StatusCode)`nBody: $($response.Content)"
} catch {
    $result = "Error: $($_.Exception.Message)"
}

# 서버 종료
Stop-Process -Id $proc.Id -Force

# 결과를 파일에 저장
$result | Out-File -FilePath "c:\Users\ICT01\Desktop\2_1\backend\server_test_result.txt" -Encoding utf8

Write-Output $result