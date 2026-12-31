@echo off
chcp 65001 >nul
title hackintosh-helper - 一键黑苹果适配
cd /d "%~dp0"
set PYTHONPATH=%~dp0src
where py >nul 2>nul && set PY=py || set PY=python
%PY% --version >nul 2>nul
if errorlevel 1 (
  echo [需要 Python] 未检测到 Python，请先到 https://www.python.org/downloads/ 安装 Python 3.10+，安装时勾选 Add to PATH。
  echo 或直接下载本项目 Releases 里的 hackintosh-helper-windows.exe，双击即可，无需 Python。
  pause
  exit /b 1
)
if "%~1"=="" (
  %PY% -m hackintosh_helper --help
  echo.
  echo 提示：把文件拖到本脚本上可直接处理；或在命令行运行 start-windows.bat [参数]
  pause
) else (
  %PY% -m hackintosh_helper %*
  pause
)
