@echo off
chcp 65001 >nul
title Fish-RAG 停止

echo 正在停止 Fish-RAG 服务...
echo.

:: 关闭前端 (Vite)
taskkill /f /im node.exe 2>nul
echo [OK] 前端已停止

:: 关闭后端 (uvicorn)
taskkill /f /im python.exe 2>nul
echo [OK] 后端已停止

echo.
echo 所有服务已停止
pause
