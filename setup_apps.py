import os

root = r'C:\Users\harshwardhan\Documents\emailauto\mailboost'

# 1. accounts/apps.py
with open(os.path.join(root, 'accounts', 'apps.py'), 'w') as f:
    f.write("from django.apps import AppConfig\n\n")
    f.write("class AccountsConfig(AppConfig):\n")
    f.write("    default_auto_field = 'django.db.models.BigAutoField'\n")
    f.write("    name = 'accounts'\n")

# 2. accounts/__init__.py
with open(os.path.join(root, 'accounts', '__init__.py'), 'w') as f:
    f.write('')

# 3. accounts/migrations/__init__.py
with open(os.path.join(root, 'accounts', 'migrations', '__init__.py'), 'w') as f:
    f.write('')

print('accounts init files created')