# Start Frontend (PowerShell)
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host "AI Web Scraper - Starting Frontend" -ForegroundColor Cyan
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host ""
Set-Location frontend
Write-Host "Installing dependencies (if needed)..." -ForegroundColor Green
npm install
Write-Host ""
Write-Host "Starting React development server on port 3000..." -ForegroundColor Green
npm run dev
