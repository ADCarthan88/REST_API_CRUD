#!/usr/bin/env python
"""
Test script to verify Django project setup
Run this before starting the server to check for configuration errors
"""
import os
import sys
import django
from django.conf import settings
from django.core.management import execute_from_command_line

def test_django_setup():
    """Test basic Django configuration"""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'my_cutsom_api.settings')
    
    try:
        django.setup()
        print("[OK] Django setup successful")
        
        # Test imports
        from products.models import Product
        from users.models import User
        from products.serializers import ProductSerializer
        from users.serializers import UserSerializer
        print("[OK] All models and serializers imported successfully")
        
        # Test settings
        print(f"[OK] Database engine: {settings.DATABASES['default']['ENGINE']}")
        print(f"[OK] Installed apps: {len(settings.INSTALLED_APPS)} apps")
        print("[OK] Project configuration is valid")
        
        return True
        
    except Exception as e:
        print(f"[ERROR] {e}")
        return False

if __name__ == '__main__':
    success = test_django_setup()
    if success:
        print("\n[SUCCESS] Project is ready to run!")
        print("Next steps:")
        print("1. python manage.py makemigrations")
        print("2. python manage.py migrate")
        print("3. python manage.py createsuperuser")
        print("4. python manage.py runserver")
    else:
        print("\n[ERROR] Please fix the errors above before running the server")