#!/bin/bash
# One-click start for Mac/Linux: run with  ./run_mac_linux.sh  (first time: chmod +x run_mac_linux.sh)
cd "$(dirname "$0")"
command -v python3 >/dev/null || { echo "Install Python 3 from https://www.python.org/downloads/"; exit 1; }
[ -d .venv ] || { echo "First run: creating the environment (1-3 minutes)..."; python3 -m venv .venv; }
source .venv/bin/activate
python -m pip install --quiet --upgrade pip
python -m pip install --quiet -r requirements.txt
python -m streamlit run app.py
