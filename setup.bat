@echo off
echo Setting up Custom REST API...

echo Installing dependencies...
pip install -r requirements.txt

echo Testing Django configuration...
python test_setup.py

echo Creating migrations...
python manage.py makemigrations

echo Applying migrations...
python manage.py migrate

echo Setup complete!
echo.
echo To create a superuser, run: python manage.py createsuperuser
echo To start the server, run: python manage.py runserver
echo.
echo API will be available at:
echo - Products: http://localhost:8000/api/products/
echo - Users: http://localhost:8000/api/users/
echo - Admin: http://localhost:8000/admin/
echo - Swagger: http://localhost:8000/swagger/
pause