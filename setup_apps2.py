import os

root = r'C:\Users\harshwardhan\Documents\emailauto\mailboost'

apps = {
    'accounts': "from django.apps import AppConfig\n\nclass AccountsConfig(AppConfig):\n    default_auto_field = 'django.db.models.BigAutoField'\n    name = 'accounts'\n",
    'subscribers': "from django.apps import AppConfig\n\nclass SubscribersConfig(AppConfig):\n    default_auto_field = 'django.db.models.BigAutoField'\n    name = 'subscribers'\n",
    'campaigns': "from django.apps import AppConfig\n\nclass CampaignsConfig(AppConfig):\n    default_auto_field = 'django.db.models.BigAutoField'\n    name = 'campaigns'\n",
    'templates_manager': "from django.apps import AppConfig\n\nclass TemplatesManagerConfig(AppConfig):\n    default_auto_field = 'django.db.models.BigAutoField'\n    name = 'templates_manager'\n",
    'automation': "from django.apps import AppConfig\n\nclass AutomationConfig(AppConfig):\n    default_auto_field = 'django.db.models.BigAutoField'\n    name = 'automation'\n",
    'analytics': "from django.apps import AppConfig\n\nclass AnalyticsConfig(AppConfig):\n    default_auto_field = 'django.db.models.BigAutoField'\n    name = 'analytics'\n",
    'reports': "from django.apps import AppConfig\n\nclass ReportsConfig(AppConfig):\n    default_auto_field = 'django.db.models.BigAutoField'\n    name = 'reports'\n",
    'notifications': "from django.apps import AppConfig\n\nclass NotificationsConfig(AppConfig):\n    default_auto_field = 'django.db.models.BigAutoField'\n    name = 'notifications'\n",
}

for app_name, content in apps.items():
    with open(os.path.join(root, app_name, 'apps.py'), 'w') as f:
        f.write(content)
    print(f'{app_name}/apps.py created')

# __init__.py files
for app_name in apps.keys():
    with open(os.path.join(root, app_name, '__init__.py'), 'w') as f:
        f.write('')
    print(f'{app_name}/__init__.py created')

# migrations __init__.py
for app_name in apps.keys():
    migration_init = os.path.join(root, app_name, 'migrations', '__init__.py')
    if not os.path.exists(migration_init):
        with open(migration_init, 'w') as f:
            f.write('')
        print(f'{app_name}/migrations/__init__.py created')

print('All apps.py and __init__.py files created')