#!/usr/bin/env bash
set -euo pipefail

echo "Building DayZ Manager (PyInstaller)..."
if ! command -v pyinstaller >/dev/null 2>&1; then
  echo "pyinstaller not found. Install with: pip install pyinstaller"
  exit 1
fi

pyinstaller --onefile --add-data "web/static:./web/static" --name dayz-manager app/main.py
echo "Build complete. Dist: dist/dayz-manager"
