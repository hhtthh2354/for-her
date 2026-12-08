@echo off
cd /d "%-dp0"
python -m venv .venv
call .venv\scripts\activate
python -m pip install --upgrade pip
python -m pip install -requirements.txt
echo.
echo Устновилось!
pause
