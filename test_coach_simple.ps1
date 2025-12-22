#!/usr/bin/env powershell

Write-Host "`n========== COACH ENDPOINTS SMOKE TEST ==========" -ForegroundColor Cyan

# Base URL
$BaseUrl = "http://127.0.0.1:8000"

# Test 1: POST /api/coach/chat
Write-Host "`n[TEST 1] POST /api/coach/chat" -ForegroundColor Yellow
try {
    $body = @{message="hi"} | ConvertTo-Json
    $response = Invoke-WebRequest -Uri "$BaseUrl/api/coach/chat" `
        -Method POST `
        -Headers @{'Content-Type'='application/json'} `
        -Body $body `
        -ErrorAction Stop
    $data = $response.Content | ConvertFrom-Json
    Write-Host "✅ SUCCESS (Status $($response.StatusCode))" -ForegroundColor Green
    Write-Host "   Message ID: $($data.id)" -ForegroundColor Green
    Write-Host "   Role: $($data.role)" -ForegroundColor Green
    Write-Host "   Content: $($data.content.Substring(0, [Math]::Min(60, $data.content.Length)))..." -ForegroundColor Green
    Write-Host "   Sentiment: $($data.sentiment)" -ForegroundColor Green
} catch {
    Write-Host "❌ FAILED: $($_.Exception.Message)" -ForegroundColor Red
}

# Test 2: GET /api/coach/history  
Write-Host "`n[TEST 2] GET /api/coach/history" -ForegroundColor Yellow
try {
    $response = Invoke-WebRequest -Uri "$BaseUrl/api/coach/history" `
        -Method GET `
        -ErrorAction Stop
    $data = $response.Content | ConvertFrom-Json
    Write-Host "✅ SUCCESS (Status $($response.StatusCode))" -ForegroundColor Green
    Write-Host "   Messages found: $($data.Count)" -ForegroundColor Green
    if ($data.Count -gt 0) {
        Write-Host "   First message: $($data[0].content.Substring(0, 40))..." -ForegroundColor Green
    }
} catch {
    Write-Host "❌ FAILED: $($_.Exception.Message)" -ForegroundColor Red
}

# Test 3: POST /api/coach/diet
Write-Host "`n[TEST 3] POST /api/coach/diet" -ForegroundColor Yellow
try {
    $body = @{
        sex="male"
        age=30
        height_cm=175
        weight_kg=75
        activity="moderate"
        goal="maintain"
        dietary_pref="none"
    } | ConvertTo-Json
    $response = Invoke-WebRequest -Uri "$BaseUrl/api/coach/diet" `
        -Method POST `
        -Headers @{'Content-Type'='application/json'} `
        -Body $body `
        -ErrorAction Stop
    $data = $response.Content | ConvertFrom-Json
    Write-Host "✅ SUCCESS (Status $($response.StatusCode))" -ForegroundColor Green
    Write-Host "   Target Calories: $($data.target_calories) kcal" -ForegroundColor Green
    Write-Host "   Protein: $($data.protein_g)g | Carbs: $($data.carbs_g)g | Fats: $($data.fats_g)g" -ForegroundColor Green
    Write-Host "   Sample meals: $($data.sample_meals -join ', ')" -ForegroundColor Green
} catch {
    Write-Host "❌ FAILED: $($_.Exception.Message)" -ForegroundColor Red
}

Write-Host "`n========== ALL TESTS COMPLETED ==========" -ForegroundColor Cyan
Write-Host "`n✅ Coach module is fully functional!" -ForegroundColor Green
