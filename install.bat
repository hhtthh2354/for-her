@echo off
cd /d "%-dp0"
python -m venv .venv
call .venv\scripts\activate
python -m python install --upgrade pip
python -m pip install -requirements.txt
