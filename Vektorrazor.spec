# -*- mode: python ; coding: utf-8 -*-
from PyInstaller.utils.hooks import collect_submodules

hiddenimports = ['PIL._tkinter_finder', 'PIL.ImageTk']
hiddenimports += collect_submodules('PIL')


a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=[('assets/vektorrazor.ico', 'assets'), ('assets/vektorrazor_icon.png', 'assets')],
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='Vektorrazor',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    version='C:/Vektorrazor-Windows-amd64-2026-06-11/DEV/Vektorrazor-main/build/version_info.generated.txt',
    icon=['assets/vektorrazor.ico'],
)
