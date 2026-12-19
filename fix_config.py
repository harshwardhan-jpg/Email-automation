import os
dist = r'C:\Users\harshwardhan\AppData\Local\Programs\Python\Python314\Lib\site-packages\django\apps'
os.makedirs(dist, exist_ok=True)
with open(os.path.join(dist, 'config.py'), 'w') as f:
    f.write('from django.apps import AppConfig\n\nclass AppConfig:\n    pass')
print('config.py created')