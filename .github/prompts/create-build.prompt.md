---
name: create-build
description: Створює складання і тести через skill build-and-test.
agent: build-engineer
---

# create-build

## Передумови
Є src/hello.py.

## Дії
Прочитай .github/skills/build-and-test/SKILL.md і застосуй його.

## Очікувані файли
requirements.txt, tests/test_hello.py, ci.sh, ci.bat, scripts/check.py

## Перевірка
Запусти .\ci.bat на Windows або bash ci.sh. Код виходу 0.

## Повідомлення про помилку
ERROR create-build: <причина та спосіб виправлення>
