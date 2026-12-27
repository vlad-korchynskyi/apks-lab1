---
name: build-and-test
description: Створює складання у venv, юніт-тест BasicAddition, виконуваний файл hello і скрипт перевірки.
---

# build-and-test

## Коли застосовувати
Під час команди create-build.

## Входи
Наявний src/hello.py з функцією add.

## Виходи
requirements.txt, tests/test_hello.py, ci.sh, ci.bat, scripts/check.py, виконуваний файл у dist/

## Правила
Створюй файли точно за шаблонами нижче, без коментарів. Якщо файл уже є і збігається з шаблоном, не змінюй його. Якщо відрізняється, покажи різницю та запитай.

## Шаблони

### `requirements.txt`

````text
pytest
pyinstaller
pyyaml
````

### `tests/test_hello.py`

````python
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))

from hello import add, greeting


def test_BasicAddition():
    assert add(2, 3) == 5


def test_Greeting():
    assert greeting() == "Hello, World!"
````

### `ci.sh`

````bash
#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
[ -d .venv ] || python3 -m venv .venv
if [ -f .venv/Scripts/python.exe ]; then PY=.venv/Scripts/python.exe; else PY=.venv/bin/python; fi
"$PY" -m pip install --quiet -r requirements.txt
"$PY" -m pytest -v tests
"$PY" -m PyInstaller --noconfirm --onefile --name hello src/hello.py
./dist/hello
````

### `ci.bat`

````bat
@echo off
cd /d "%~dp0"
if not exist .venv python -m venv .venv || exit /b 1
.venv\Scripts\python.exe -m pip install --quiet -r requirements.txt || exit /b 1
.venv\Scripts\python.exe -m pytest -v tests || exit /b 1
.venv\Scripts\python.exe -m PyInstaller --noconfirm --onefile --name hello src\hello.py || exit /b 1
dist\hello.exe || exit /b 1
````

### `scripts/check.py`

````python
import pathlib
import subprocess
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
failed = []


def report(name, ok):
    print(f"[{'PASS' if ok else 'FAIL'}] {name}")
    if not ok:
        failed.append(name)


required = [
    ".github/agents/build-engineer.agent.md",
    ".github/skills/project-scaffold/SKILL.md",
    ".github/skills/build-and-test/SKILL.md",
    ".github/skills/github-actions/SKILL.md",
    ".github/workflows/ci.yml",
    "src/hello.py",
    "tests/test_hello.py",
    "requirements.txt",
    "ci.sh",
    "ci.bat",
    ".gitignore",
    "README.md",
    "docs/architecture.md",
    "docs/usage.md",
    "docs/ai-log.md",
]
required += [
    f".github/prompts/{n}.prompt.md"
    for n in ["git-init", "create-project", "create-build", "create-actions", "check", "init"]
]
for path in required:
    report(f"file {path}", (ROOT / path).is_file())

try:
    text = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
    data = yaml.safe_load(text)
    systems = data["jobs"]["build"]["strategy"]["matrix"]["os"]
    report("workflow matrix", set(systems) == {"ubuntu-latest", "windows-latest", "macos-15-intel"})
    report("workflow scripts", "ci.sh" in text and "ci.bat" in text)
except Exception as error:
    report(f"workflow yaml: {error}", False)

tests = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests"], cwd=ROOT)
report("unit tests", tests.returncode == 0)

exe = ROOT / "dist" / ("hello.exe" if sys.platform == "win32" else "hello")
report("executable", exe.is_file())

tracked = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True)
bad = [p for p in tracked.stdout.splitlines() if p.startswith((".venv/", "build/", "dist/")) or p.endswith(".env")]
report("git has no build files or secrets", tracked.returncode == 0 and not bad)

print("RESULT:", "FAIL" if failed else "PASS")
sys.exit(1 if failed else 0)
````

## Приклад входу
src/hello.py з функцією add

## Очікуваний результат і перевірки
- Windows: ci.bat; Linux, macOS: bash ci.sh
- тести test_BasicAddition і test_Greeting проходять
- у dist/ є hello (hello.exe)

## Типова помилка
pip не завантажує пакети: перевірити мережу та версію Python, видалення .venv виконує лише користувач.
