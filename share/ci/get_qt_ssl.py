import common as c
from config import ssl_dir, os_name
import os
import shutil

c.print('>> Copying local OpenSSL for Qt for {}'.format(os_name))

if os_name == 'win64':
    os.makedirs(os.path.join(ssl_dir, 'bin'), exist_ok=True)
    search_paths = [
        r'C:\Program Files\Git\mingw64\bin',
        r'C:\Strawberry\c\bin',
        r'C:\hostedtoolcache\windows\Python\3.11.9\x64\DLLs',
        r'C:\Windows\System32'
    ]
    found = 0
    for folder in search_paths:
        if not os.path.exists(folder):
            continue
        for f in os.listdir(folder):
            if f.lower() in ('libcrypto-1_1-x64.dll', 'libssl-1_1-x64.dll'):
                src = os.path.join(folder, f)
                dst = os.path.join(ssl_dir, 'bin', f)
                if not os.path.exists(dst):
                    shutil.copy2(src, dst)
                    c.print('>> Copied {} from {}'.format(f, folder))
                    found += 1
        if found >= 2:
            break

elif os_name == 'linux':
    os.makedirs(ssl_dir, exist_ok=True)

elif os_name == 'macos':
    exit(0)
