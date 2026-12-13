# -*- mode: python ; coding: utf-8 -*-
"""
PyInstaller recipe for VICTool.

Build (from the repository root, inside the conda environment):

    pip install pyinstaller pillow
    pyinstaller packaging/victool.spec --noconfirm

Result in dist/:
    Windows / Linux : dist/VICTool/          (run VICTool.exe / VICTool)
    macOS           : dist/VICTool.app
"""

import os
import sys

ROOT = os.path.abspath(os.path.join(SPECPATH, '..'))
ICON = os.path.join(SPECPATH, 'victool_icon.png')   # converted to .ico/.icns by Pillow

a = Analysis(
    [os.path.join(ROOT, 'ViCTool1.0.py')],
    pathex=[ROOT],
    datas=[(os.path.join(ROOT, 'imagen_logo', 'ViCTool.png'), 'imagen_logo')],
    hiddenimports=['selftest'],
    excludes=[
        'tkinter', 'IPython', 'jupyter', 'notebook', 'pytest',
        'PyQt6', 'PySide2', 'PySide6',
        'matplotlib.backends.backend_tkagg',
    ],
    noarchive=False,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='VICTool',
    console=False,          # no terminal window behind the application
    icon=ICON,
)

coll = COLLECT(exe, a.binaries, a.datas, name='VICTool')

if sys.platform == 'darwin':
    app = BUNDLE(
        coll,
        name='VICTool.app',
        icon=ICON,
        bundle_identifier='org.victool.app',
        info_plist={'NSHighResolutionCapable': True},
    )
