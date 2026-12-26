---
name: create-project
description: Створює початковий проєкт через skill project-scaffold.
agent: build-engineer
---

# create-project

## Передумови
Виконано git-init, доступний Python 3.10+.

## Дії
Прочитай .github/skills/project-scaffold/SKILL.md і застосуй його.

## Очікувані файли
src/hello.py, run.sh, run.bat, .gitignore, .gitattributes

## Перевірка
Запусти run.bat на Windows або bash run.sh. Очікується Hello, World!

## Повідомлення про помилку
ERROR create-project: <причина та спосіб виправлення>
