---
name: project-scaffold
description: Створює мінімальний Python-проєкт Hello World зі структурою каталогів, .gitignore і скриптами запуску.
---

# project-scaffold

## Коли застосовувати
Під час команди create-project.

## Входи
Мова: Python. Назва: hello.

## Виходи
src/hello.py, run.sh, run.bat, .gitignore, .gitattributes

## Правила
Створюй файли точно за шаблонами нижче, без коментарів. Якщо файл уже є і збігається з шаблоном, не змінюй його. Якщо відрізняється, покажи різницю та запитай.

## Шаблони

### `src/hello.py`

````python
def add(a: int, b: int) -> int:
    return a + b


def greeting() -> str:
    return "Hello, World!"


def main() -> None:
    print(greeting())


if __name__ == "__main__":
    main()
````

### `run.sh`

````bash
#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
[ -d .venv ] || python3 -m venv .venv
if [ -f .venv/Scripts/python.exe ]; then PY=.venv/Scripts/python.exe; else PY=.venv/bin/python; fi
"$PY" src/hello.py
````

### `run.bat`

````bat
@echo off
cd /d "%~dp0"
if not exist .venv python -m venv .venv || exit /b 1
.venv\Scripts\python.exe src\hello.py
````

### `.gitignore`

````text
.venv/
build/
dist/
__pycache__/
.pytest_cache/
*.spec
*.pyc
.env
````

### `.gitattributes`

````text
*.sh text eol=lf
*.bat text eol=crlf
````

## Приклад входу
language=Python, name=hello

## Очікуваний результат і перевірки
- src/hello.py існує
- run.bat (Windows) або bash run.sh (Linux, macOS) друкує Hello, World!
- коментарів у коді немає

## Типова помилка
Команда python не знайдена: встановити Python 3.10+ і додати його в PATH, потім повторити команду.
