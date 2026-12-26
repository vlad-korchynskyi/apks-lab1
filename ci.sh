#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
[ -d .venv ] || python3 -m venv .venv
if [ -f .venv/Scripts/python.exe ]; then PY=.venv/Scripts/python.exe; else PY=.venv/bin/python; fi
"$PY" -m pip install --quiet -r requirements.txt
"$PY" -m pytest -v tests
"$PY" -m PyInstaller --noconfirm --onefile --name hello src/hello.py
./dist/hello
