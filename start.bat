@echo off
echo Starting ResumeCraft...

echo Activating virtual environment...
call venv\Scripts\Activate.ps1

echo Starting development server...
python manage.py runserver

pause