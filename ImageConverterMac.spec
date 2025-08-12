# -*- mode: python ; coding: utf-8 -*-
# macOS build specification for Image Converter

block_cipher = None

a = Analysis(
    ['convert_gui.py'],
    pathex=[],
    binaries=[],
    datas=[('icon.ico', '.')],
    hiddenimports=[
        'pillow_heif',
        'pillow_heif._pillow_heif',
        'PIL._tkinter_finder',
        'tkinter',
        'tkinter.ttk',
        'tkinter.filedialog',
        'tkinter.messagebox',
        'threading'
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='ImageConverter',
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
)

# Create macOS app bundle
app = BUNDLE(
    exe,
    name='ImageConverter.app',
    icon='icon.ico',
    bundle_identifier='com.imageconverter.app',
    info_plist={
        'NSHighResolutionCapable': 'True',
        'CFBundleShortVersionString': '1.0.0',
        'CFBundleVersion': '1.0.0',
        'CFBundleDisplayName': 'Image Converter',
        'NSHumanReadableCopyright': 'Copyright © 2025',
        'LSApplicationCategoryType': 'public.app-category.graphics-design',
        'NSDocumentsFolderUsageDescription': 'This app converts images to JPG format',
        'NSDesktopFolderUsageDescription': 'This app converts images to JPG format',
    },
)
