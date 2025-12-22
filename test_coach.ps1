#!/usr/bin/env powershell

Write-Host "Testing Coach Endpoints..." -ForegroundColor Cyan

# Test 1: POST /api/coach/chat
Write-Host "`n[TEST 1] POST /api/coach/chat" -ForegroundColor Yellow
$body = @{message="hi"} | ConvertTo-Json
try {
    $response = Invoke-WebRequest -Uri http://127.0.0.1:8000/api/coach/chat `
        -Method POST `
        -Headers @{'Content-Type'='application/json'} `
        -Body $body `
        -ErrorAction Stop
    Write-Host "✅ Status: $($response.StatusCode)" -ForegroundColor Green
    $content = $response.Content | ConvertFrom-Json
    Write-Host "Response: $($content | ConvertTo-Json -Depth 3)" -ForegroundColor Green
} catch {
    Write-Host "❌ Error: $($_.Exception.Message)" -ForegroundColor Red
}

# Test 2: GET /api/coach/history
Write-Host "`n[TEST 2] GET /api/coach/history" -ForegroundColor Yellow
try {
    $response = Invoke-WebRequest -Uri http://127.0.0.1:8000/api/coach/history `
        -Method GET `
        -ErrorAction Stop
    Write-Host "✅ Status: $($response.StatusCode)" -ForegroundColor Green
    $content = $response.Content | ConvertFrom-Json
    Write-Host "Response (first 3 items): $($content[0..2] | ConvertTo-Json)" -ForegroundColor Green
} catch {
    Write-Host "❌ Error: $($_.Exception.Message)" -ForegroundColor Red
}

# Test 3: POST /api/coach/diet
Write-Host "`n[TEST 3] POST /api/coach/diet" -ForegroundColor Yellow
$body = @{
    sex="male"
    age=30
    height_cm=175
    weight_kg=75
    activity="moderate"
    goal="maintain"
    dietary_pref="none"
} | ConvertTo-Json
try {
    $response = Invoke-WebRequest -Uri http://127.0.0.1:8000/api/coach/diet `
        -Method POST `
        -Headers @{'Content-Type'='application/json'} `
        -Body $body `
        -ErrorAction Stop
    Write-Host "✅ Status: $($response.StatusCode)" -ForegroundColor Green
    $content = $response.Content | ConvertFrom-Json
    Write-Host "Response: $($content | ConvertTo-Json -Depth 2)" -ForegroundColor Green
} catch {
    Write-Host "❌ Error: $($_.Exception.Message)" -ForegroundColor Red
}

Write-Host "`n✅ All tests completed!" -ForegroundColor Cyan
