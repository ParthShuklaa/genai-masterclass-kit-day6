@echo off
REM One-click start for Windows: creates a private Python environment, installs packages, opens the app.
cd /d "%~dp0"
where python >nul 2>nul
if errorlevel 1 (
  echo Python is not installed. Install it from https://www.python.org/downloads/ and tick "Add Python to PATH". Then run this file again.
  pause
  exit /b
)
if not exist .venv (
  echo First run: creating the environment. This takes 1-3 minutes...
  python -m venv .venv
)
call .venv\Scripts\activate.bat
python -m pip install --quiet --upgrade pip
python -m pip install --quiet -r requirements.txt
echo Opening the app in your browser. Keep this window open. Press Ctrl+C here to stop.
python -m streamlit run app.py
pause
