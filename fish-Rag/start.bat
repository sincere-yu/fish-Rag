@echo off
chcp 65001 >nul
title Fish-RAG 一键启动

echo ========================================
echo          Fish-RAG 一键启动
echo ========================================
echo.

:: 检查 uv
where uv >nul 2>&1
if %errorlevel% neq 0 (
    echo [错误] 未找到 uv，请先安装: https://github.com/astral-sh/uv
    pause
    exit /b 1
)

:: 启动后端
echo [1/2] 启动后端 (FastAPI :8000) ...
start "Fish-RAG Backend" cmd /k "cd /d %~dp0backend && uv sync && uv run uvicorn src.main:app --reload --port 8000"

:: 等待后端启动
timeout /t 3 /nobreak >nul

:: 启动前端
echo [2/2] 启动前端 (Vite :5173) ...
start "Fish-RAG Frontend" cmd /k "cd /d %~dp0web && npm run dev"

echo.
echo ========================================
echo   后端: http://localhost:8000
echo   前端: http://localhost:5173
echo   按任意键打开浏览器...
echo ========================================
pause >nul

start http://localhost:5173
