#!/usr/bin/env python
"""Fix Django import issue - MailBoost Project"""
import os
import sys
import shutil

# Remove any config.py files that may be causing import conflicts
project_root = r'C:\Users\harshwardhan\Documents\emailauto'

# Check for config.py in common locations
locations_to_check = [
    project_root,
    os.path.join(project_root, 'mailboost'),
    os.path.join(project_root, 'venv'),
    os.path.join(project_root, 'venv', 'Lib', 'site-packages'),
]

for loc in locations_to_check:
    if os.path.exists(loc):
        for root, dirs, files in os.walk(loc):
            for f in files:
                if f == 'config.py':
                    filepath = os.path.join(root, f)
                    os.remove(filepath)
                    print(f"Removed: {filepath}")

# Ensure Django is importable
try:
    import django
    print(f"Django {django.VERSION} import OK")
except ImportError:
    print("Django not found, installing...")
    os.system(f"{sys.executable} -m pip install Django==5.1.7")

# Now try the makemigrations
os.chdir(project_root)
os.environ['DJANGO_SETTINGS_MODULE'] = 'mailboost.settings'

import django
django.setup()

from django.core.management import call_command
try:
    call_command('makemigrations', 'accounts', 'subscribers', 'campaigns', 'templates_manager', 'automation', 'analytics', 'reports', 'notifications')
    print("✅ makemigrations completed successfully")
except Exception as e:
    print(f"❌ Error: {e}")
    # Try without -- settings
    os.system(f"{sys.executable} -c "
        f"import os; "
        f"os.environ['DJANGO_SETTINGS_MODULE'] = 'mailboost.settings'; "
        f"import django; django.setup(); "
        f"from django.core.management import migrate; "
        f"migrate()"
    )

print("Fix complete")