@echo off
echo Setting up ResumeCraft...

echo Creating virtual environment...
python -m venv venv

echo Activating virtual environment...
call venv\Scripts\Activate.ps1

echo Installing dependencies...
pip install -r requirements.txt

echo Creating database migrations...
python manage.py makemigrations

echo Applying migrations...
python manage.py migrate

echo Setup complete!
echo.
echo To start the application:
echo 1. Activate virtual environment: venv\Scripts\Activate.ps1
echo 2. Run server: python manage.py runserver
echo 3. Visit: http://127.0.0.1:8000/
echo.
echo To create admin user: python manage.py createsuperuser
pause