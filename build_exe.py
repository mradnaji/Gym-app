#!/usr/bin/env python3
import os
import subprocess
import shutil
from pathlib import Path
import PyInstaller.__main__

PROJECT_ROOT = Path(__file__).parent
ICON_PATH = PROJECT_ROOT / "assets" / "member_photos" / "member_1.png"  # Use first image as icon fallback
EXE_NAME = "GymManager"
DIST_DIR = PROJECT_ROOT / "dist"

def build_exe():
    """Build standalone Windows EXE with PyInstaller."""
    print("🚀 Building GymManager.exe...")
    
    # Clean previous builds
    shutil.rmtree(DIST_DIR, ignore_errors=True)
    
    # PyInstaller command
    PyInstaller.__main__.run([
        'main.py',
        '--onefile',
        '--windowed',  # No console
        '--name', EXE_NAME,
        '--icon=' + str(ICON_PATH) if ICON_PATH.exists() else '',
        '--add-data', f'{PROJECT_ROOT}/gym.db:gym.db',  # Include sample DB
        '--add-data', f'{PROJECT_ROOT}/assets;assets',  # All assets
        '--hidden-import', 'customtkinter',
        '--hidden-import', 'matplotlib',
        '--hidden-import', 'PIL',
        '--hidden-import', 'aiosqlite',
        '--collect-all', 'services',
        '--collect-all', 'ui',
        '--collect-all', 'utils',
        '--collect-all', 'database',
        '--distpath', str(DIST_DIR),
        '--workpath', str(PROJECT_ROOT / 'build'),
        '--specpath', str(PROJECT_ROOT),
    ])
    
    exe_path = DIST_DIR / f"{EXE_NAME}.exe"
    if exe_path.exists():
        print(f"✅ EXE prêt: {exe_path}")
        print("📁 Copie dans un dossier propre + gym.db pour test.")
        print("⚠️ gym.db sera recréée au premier run.")
    else:
        print("❌ Build échoué.")

if __name__ == "__main__":
    build_exe()

