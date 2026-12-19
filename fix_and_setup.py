#!/usr/bin/env python
"""
MailBoost - Complete Setup & Fix Script
This script fixes Django import issues and sets up the project completely.
"""
import os
import sys

# Add project root to Python path FIRST
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

# Set Django settings module before importing django
os.environ['DJANGO_SETTINGS_MODULE'] = 'mailboost.settings'

import django


def fix_django_config():
    """Fix Django apps/config.py if missing."""
    django_path = os.path.dirname(django.__file__)
    config_path = os.path.join(django_path, 'apps', 'config.py')
    
    if not os.path.exists(config_path):
        print(f"Creating missing {config_path}")
        with open(config_path, 'w') as f:
            f.write("""from django.apps import AppConfig


class AppConfig:
    pass
""")
    else:
        print(f"config.py already exists at {config_path}")

def remove_conflicting_config():
    """Remove any config.py that might conflict in project root."""
    config_files = [
        os.path.join(PROJECT_ROOT, 'config.py'),
        os.path.join(PROJECT_ROOT, 'mailboost', 'config.py'),
    ]
    for cf in config_files:
        if os.path.exists(cf):
            print(f"Removing conflicting {cf}")
            os.remove(cf)

def run_command(command, description):
    """Run a command and show output."""
    print(f"\n{'='*60}")
    print(f"Running: {description}")
    print(f"Command: {command}")
    print(f"{'='*60}")
    ret = os.system(command)
    if ret != 0:
        print(f"WARNING: Command failed with return code {ret}")
    else:
        print(f"SUCCESS: {description}")
    return ret

def main():
    print("=" * 60)
    print("MailBoost - Complete Setup & Fix Script")
    print("=" * 60)
    
    # Change to project directory
    os.chdir(PROJECT_ROOT)
    print(f"Project root: {PROJECT_ROOT}")
    
    print(f"Django version: {django.VERSION}")
    fix_django_config()
    remove_conflicting_config()
    
    # Run makemigrations
    run_command('python manage.py makemigrations accounts subscribers campaigns templates_manager automation analytics reports notifications', 
                'Create database migrations')
    
    # Run migrate
    run_command('python manage.py migrate', 
                'Apply database migrations')
    
    # Create superuser
    print("\nCreating superuser...")
    run_command('python manage.py shell -c "from django.contrib.auth import get_user_model; User = get_user_model(); User.objects.create_superuser(\'admin\', \'admin@mailboost.com\', \'admin123\') if not User.objects.filter(username=\'admin\').exists() else print(\'Admin already exists\')"',
                'Create admin superuser')
    
    # Create regular user
    print("\nCreating regular user...")
    run_command('python manage.py shell -c "from django.contrib.auth import get_user_model; User = get_user_model(); User.objects.create_user(\'marketer\', \'marketer@mailboost.com\', \'marketer123\') if not User.objects.filter(username=\'marketer\').exists() else print(\'Marketer already exists\')"',
                'Create marketer user')
    
    # Run demo data command
    run_command('python manage.py demo_data', 
                'Create demo data')
    
    print("\n" + "=" * 60)
    print("SETUP COMPLETE!")
    print("=" * 60)
    print("\nTo run the server:")
    print("  python manage.py runserver")
    print("\nThen open: http://127.0.0.1:8000")
    print("\nLogin credentials:")
    print("  Admin: admin / admin123")
    print("  User:  marketer / marketer123")
    print("=" * 60)

if __name__ == '__main__':
    main()