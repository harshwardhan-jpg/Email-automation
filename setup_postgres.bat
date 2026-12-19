@echo off
cd /d "%~dp0"

echo ============================================
echo MailBoost PostgreSQL Setup
echo ============================================
echo.

REM Check if venv exists
if not exist "venv\Scripts\activate.bat" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate venv
call venv\Scripts\activate.bat

REM Install requirements
echo Installing Python dependencies...
pip install -r requirements.txt

REM Run PostgreSQL setup
echo Running PostgreSQL setup...
python setup_postgres.py

pause