@echo off
cd C:\Users\harshwardhan\Documents\emailauto
call venv\Scripts\activate
python manage.py migrate
pause