a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=[('box.bmp', '.')],  # Добавляет box.bmp в корень временной директории
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=None,
    noarchive=False,
)
