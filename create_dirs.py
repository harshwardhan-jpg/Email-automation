import os

root = r'C:\Users\harshwardhan\Documents\emailauto\mailboost'

# Remove any files that should be directories
items_to_remove = ['accounts', 'subscribers', 'campaigns', 'templates_manager', 
                   'automation', 'analytics', 'reports', 'notifications']

for item in items_to_remove:
    path = os.path.join(root, item)
    if os.path.exists(path) and not os.path.isdir(path):
        os.remove(path)
        print(f'Removed old file: {item}')

# Create directories
dirs = [
    'accounts/migrations', 'accounts/templates/accounts',
    'subscribers/migrations', 'subscribers/templates/subscribers',
    'campaigns/migrations', 'campaigns/templates/campaigns',
    'templates_manager/migrations', 'templates_manager/templates/email_templates',
    'automation/migrations', 'automation/templates/automation',
    'analytics/migrations', 'analytics/templates/analytics',
    'reports/migrations', 'reports/templates/reports',
    'notifications/migrations', 'notifications/templates/notifications',
    'templates', 'static/css', 'static/js', 'static/images',
    'media', 'media/profiles'
]

for d in dirs:
    full_path = os.path.join(root, d)
    os.makedirs(full_path, exist_ok=True)
    print(f'Created: {d}')

print('Directory structure created successfully')