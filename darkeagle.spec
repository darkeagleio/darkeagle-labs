# -*- mode: python ; coding: utf-8 -*-
#
# DarkEagle Labs — PyInstaller Spec
#
# Build commands:
#   Mac/Linux:  pyinstaller darkeagle.spec
#   Windows:    pyinstaller darkeagle.spec
#
# Output binary will be in:  dist/darkeagle
#

import sys
import os

block_cipher = None

# Collect all darkeagle_labs submodules so PyInstaller finds them
added_files = [
    # Include any non-Python data files here if needed
    # ("darkeagle_labs/data", "darkeagle_labs/data"),
]

hidden_imports = [
    "darkeagle_labs",
    "darkeagle_labs.app",
    "darkeagle_labs.db",
    "darkeagle_labs.models",
    "darkeagle_labs.engine",
    "darkeagle_labs.engine.level_engine",
    "darkeagle_labs.engine.validation_engine",
    "darkeagle_labs.engine.secret_engine",
    "darkeagle_labs.engine.badge_engine",
    "darkeagle_labs.ui",
    "darkeagle_labs.ui.screens",
    "darkeagle_labs.ui.components",
    "darkeagle_labs.content",
    "darkeagle_labs.content.levels",
    "darkeagle_labs.content.secrets",
    "darkeagle_labs.utils",
    "darkeagle_labs.utils.helpers",
    # Textual internals that may be missed
    "textual",
    "textual.app",
    "textual.screen",
    "textual.widgets",
    "textual.widgets._input",
    "textual.widgets._static",
    "textual.widgets._footer",
    "textual.widgets._rich_log",
    "textual.containers",
    "textual.binding",
    "textual.css",
    "textual.css.query",
    "textual.geometry",
    "textual.color",
    "textual.reactive",
    "textual.worker",
    "rich",
    "rich.text",
    "rich.console",
    "rich.markup",
    "rich.style",
    "rich.panel",
    "rich.table",
    "rich.progress",
    "sqlite3",
]

a = Analysis(
    ["main.py"],
    pathex=[os.path.abspath(".")],
    binaries=[],
    datas=added_files,
    hiddenimports=hidden_imports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        "tkinter",
        "unittest",
        "email",
        "xml",
        "pydoc",
        "doctest",
        "difflib",
        "inspect",
        "ast",
        "logging.handlers",
        "multiprocessing",
        "asyncio.unix_events",  # omit on Windows builds
    ],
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
    name="darkeagle",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,          # Must be True — this is a terminal app
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    # Windows icon (optional — add a .ico file if desired)
    # icon="assets/darkeagle.ico",
)
