# Використання

## Агент
1. Встановити Git, Python 3.10+, VS Code з GitHub Copilot.
2. Відкрити корінь репозиторію.
3. У Copilot Chat виконати `/lab-init`.
4. Для перевірки виконати `/check`.

## Складання і тести
Windows (PowerShell): `.\ci.bat`

Linux, macOS: `bash ci.sh`

## Локальна перевірка
Windows: `.venv\Scripts\python.exe scripts/check.py`

Linux, macOS: `.venv/bin/python scripts/check.py`

## Запуск програми
Windows: `.\run.bat` або `.\dist\hello.exe`

Linux, macOS: `bash run.sh` або `./dist/hello`
