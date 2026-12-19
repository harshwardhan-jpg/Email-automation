import os
import sys
import django

# Add project root to Python path
project_root = os.path.dirname(os.path.abspath(__file__))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

# Add mailboost/ directory to Python path
mailboost_dir = os.path.join(project_root, 'mailboost')
if mailboost_dir not in sys.path:
    sys.path.insert(0, mailboost_dir)

# Set Django settings module
os.environ['DJANGO_SETTINGS_MODULE'] = 'mailboost.settings'

# Setup Django
django.setup()

from django.contrib.auth import get_user_model
User = get_user_model()

# Create admin user
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@mailboost.com', 'admin123')
    print("Admin user created: admin / admin123")
else:
    print("Admin user already exists")

# Create regular user
if not User.objects.filter(username='marketer').exists():
    User.objects.create_user('marketer', 'marketer@mailboost.com', 'marketer123')
    print("Regular user created: marketer / marketer123")
else:
    print("Regular user already exists")