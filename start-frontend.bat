@echo off
echo =====================================
echo AI Web Scraper - Starting Frontend
echo =====================================
echo.
cd frontend
echo Installing dependencies (if needed)...
call npm install
echo.
echo Starting React development server on port 3000...
call npm run dev
