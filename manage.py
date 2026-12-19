import os
import sys

# Add project root to Python path
project_root = os.path.dirname(os.path.abspath(__file__))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

# Add mailboost/ directory to Python path so apps can be found directly
mailboost_dir = os.path.join(project_root, 'mailboost')
if mailboost_dir not in sys.path:
    sys.path.insert(0, mailboost_dir)

# Set Django settings module
os.environ['DJANGO_SETTINGS_MODULE'] = 'mailboost.settings'

try:
    from django.core.management import execute_from_command_line
except ImportError as exc:
    raise ImportError(
        "Couldn't import Django. Are you sure it's installed and "
        "available on your PYTHONPATH environment variable? Did you "
        "forget to activate a virtual environment?"
    ) from exc

if __name__ == '__main__':
    execute_from_command_line(sys.argv)
