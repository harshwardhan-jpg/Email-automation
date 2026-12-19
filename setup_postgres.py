#!/usr/bin/env python
"""
PostgreSQL setup script for MailBoost Django project.

This script helps you migrate from SQLite to PostgreSQL.
Run it AFTER installing PostgreSQL and creating a database/user.

Usage:
    python setup_postgres.py
"""

import os
import sys
import django
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mailboost.settings')
django.setup()

from django.core.management import call_command


def check_postgres_driver():
    """Check if psycopg2 is installed."""
    try:
        import psycopg2  # noqa: F401
        print("✅ psycopg2-binary is installed")
        return True
    except ImportError:
        print("❌ psycopg2-binary is NOT installed")
        print("   Install it with: pip install psycopg2-binary")
        return False


def check_database_connection():
    """Test the database connection."""
    from django.db import connection
    try:
        connection.ensure_connection()
        print("✅ Database connection successful")
        print(f"   Engine: {connection.settings_dict['ENGINE']}")
        print(f"   Database: {connection.settings_dict['NAME']}")
        return True
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        return False


def run_migrations():
    """Run Django migrations."""
    try:
        call_command('migrate')
        print("✅ Migrations completed successfully")
        return True
    except Exception as e:
        print(f"❌ Migrations failed: {e}")
        return False


def create_superuser():
    """Create a superuser if none exists."""
    from django.contrib.auth.models import User
    if User.objects.filter(is_superuser=True).exists():
        print("✅ Superuser already exists")
        return True

    username = input("Enter superuser username (default: admin): ").strip() or 'admin'
    email = input("Enter superuser email (default: admin@mailboost.com): ").strip() or 'admin@mailboost.com'
    password = input("Enter superuser password (default: admin123): ").strip() or 'admin123'

    try:
        User.objects.create_superuser(username, email, password)
        print(f"✅ Superuser '{username}' created successfully")
        return True
    except Exception as e:
        print(f"❌ Failed to create superuser: {e}")
        return False


def main():
    print("=" * 60)
    print("MailBoost PostgreSQL Setup")
    print("=" * 60)

    # Check settings
    from django.conf import settings
    db = settings.DATABASES['default']
    print(f"\nCurrent database configuration:")
    print(f"  ENGINE: {db['ENGINE']}")
    print(f"  NAME: {db['NAME']}")
    print(f"  HOST: {db['HOST']}")
    print(f"  PORT: {db['PORT']}")

    if 'postgresql' not in db['ENGINE']:
        print("\n⚠️  You are not using PostgreSQL. Update your .env file:")
        print("   DB_ENGINE=django.db.backends.postgresql")
        print("   DB_NAME=your_db_name")
        print("   DB_USER=your_db_user")
        print("   DB_PASSWORD=your_db_password")
        print("   DB_HOST=your_db_host")
        print("   DB_PORT=5432")
        response = input("\nContinue anyway? (y/N): ").strip().lower()
        if response != 'y':
            print("Setup cancelled.")
            return

    # Step 1: Check driver
    if not check_postgres_driver():
        print("\nInstalling psycopg2-binary...")
        os.system(f"{sys.executable} -m pip install psycopg2-binary")
        if not check_postgres_driver():
            print("❌ Cannot proceed without psycopg2-binary")
            return

    # Step 2: Check connection
    if not check_database_connection():
        print("\n❌ Cannot connect to the database. Please check your .env settings.")
        print("   Make sure PostgreSQL is running and the database/user exist.")
        return

    # Step 3: Run migrations
    if not run_migrations():
        return

    # Step 4: Create superuser
    create_superuser()

    print("\n" + "=" * 60)
    print("PostgreSQL setup complete! 🎉")
    print("=" * 60)
    print("\nNext steps:")
    print("  1. Run: python manage.py runserver 127.0.0.1:8000")
    print("  2. Or deploy with Gunicorn: gunicorn mailboost.wsgi:application")


if __name__ == '__main__':
    main()