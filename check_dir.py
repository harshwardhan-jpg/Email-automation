import os

path = r'C:\Users\harshwardhan\Documents\emailauto\mailboost\accounts'
print('exists:', os.path.exists(path))
print('is_dir:', os.path.isdir(path))
print('contents:', os.listdir(path) if os.path.isdir(path) else 'N/A')