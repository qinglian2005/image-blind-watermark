@echo off
chcp 65001 >nul
cd /d "%~dp0"

rem 直接使用 PATH 中的 Python；首次运行请先安装依赖：pip install -r requirements.txt
python watermark_gui.py

if errorlevel 1 (
    echo.
    echo 运行出错。如缺少依赖，请先执行：pip install -r requirements.txt
    pause
)
