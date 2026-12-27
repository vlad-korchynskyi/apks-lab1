---
name: github-actions
description: Створює CI workflow GitHub Actions з матрицею Windows, Linux і macOS.
---

# github-actions

## Коли застосовувати
Під час команди create-actions.

## Входи
Наявні ci.sh і ci.bat.

## Виходи
.github/workflows/ci.yml

## Правила
Створюй файли точно за шаблонами нижче, без коментарів. Якщо файл уже є і збігається з шаблоном, не змінюй його. Якщо відрізняється, покажи різницю та запитай.

## Шаблони

### `.github/workflows/ci.yml`

````yaml
name: CI

on:
  push:
    branches: [develop, master, "feature/**"]
  pull_request:
    branches: [develop, master]

jobs:
  build:
    strategy:
      fail-fast: false
      matrix:
        os: [ubuntu-latest, windows-latest, macos-15-intel]
    runs-on: ${{ matrix.os }}
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - if: runner.os != 'Windows'
        run: bash ci.sh
      - if: runner.os == 'Windows'
        run: .\ci.bat
        shell: cmd
      - uses: actions/upload-artifact@v4
        with:
          name: hello-${{ matrix.os }}
          path: dist/
          if-no-files-found: error
````

## Приклад входу
наявні ci.sh, ci.bat

## Очікуваний результат і перевірки
- YAML коректний
- одна job із трьома ОС
- збирання виконують лише ci.sh і ci.bat
- секретів немає

## Типова помилка
Job падає на одній ОС: відкрити лог кроку, виправити відповідний скрипт і шаблон через AI, записати в docs/ai-log.md.
