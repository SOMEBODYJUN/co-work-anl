@echo off
cd /d "%~dp0.."
py -3 -m venv .venv || exit /b 1
.venv\Scripts\python.exe -m pip install ".[app,bench]" || exit /b 1
.venv\Scripts\mdph-recon.exe web --cache .cache
