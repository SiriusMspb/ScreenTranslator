import common as c
from config import ssl_dir, os_name
import os
import shutil

c.print('>> Downloading ssl for Qt for {}'.format(os_name))

if os_name == 'win64':
    # Скачиваем готовый OpenSSL 1.1.1w x64 (совместимый с Qt 5)
    url = 'https://github.com' + 'CristiFati/' + 'Prebuilt-Binaries/' + 'raw/master/OpenSSL/v1.1.1/OpenSSL-1.1.1w-Win-pc064.zip'
    file_name = 'openssl_win64.zip'
    c.download(url, file_name)
    c.extract(file_name, 'openssl_temp')
    
    os.makedirs(os.path.join(ssl_dir, 'bin'), exist_ok=True)
    # Ищем распакованные dll (libcrypto-1_1-x64.dll и libssl-1_1-x64.dll) и копируем в ssl_dir/bin
    for root, dirs, files in os.walk('openssl_temp'):
        for f in files:
            if f.endswith('.dll'):
                shutil.copy2(os.path.join(root, f), os.path.join(ssl_dir, 'bin', f))

elif os_name == 'linux':
    # На Linux системный OpenSSL уже установлен в Ubuntu, создаем пустую заглушку папки
    os.makedirs(ssl_dir, exist_ok=True)

elif os_name == 'macos':
    exit(0)
