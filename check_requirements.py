#!/usr/bin/env python
"""
Check if all required packages are installed
"""
import sys

required_packages = [
    'django',
    'djangorestframework', 
    'corsheaders',
    'psycopg2',
    'decouple',
    'drf_yasg'
]

def check_packages():
    missing = []
    for package in required_packages:
        try:
            __import__(package)
            print(f"[OK] {package}")
        except ImportError:
            missing.append(package)
            print(f"[MISSING] {package}")
    
    if missing:
        print(f"\n[ERROR] Missing packages: {', '.join(missing)}")
        print("Run: pip install -r requirements.txt")
        return False
    else:
        print("\n[SUCCESS] All required packages are installed!")
        return True

if __name__ == '__main__':
    check_packages()