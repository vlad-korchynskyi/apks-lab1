@echo off
cd /d "%~dp0"
if not exist .venv python -m venv .venv || exit /b 1
.venv\Scripts\python.exe -m pip install --quiet -r requirements.txt || exit /b 1
.venv\Scripts\python.exe -m pytest -v tests || exit /b 1
.venv\Scripts\python.exe -m PyInstaller --noconfirm --onefile --name hello src\hello.py || exit /b 1
dist\hello.exe || exit /b 1
