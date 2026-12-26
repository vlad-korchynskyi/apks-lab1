---
name: check
description: Перевіряє проєкт, нічого не змінюючи.
agent: build-engineer
---

# check

## Передумови
Виконано create-build.

## Дії
Не редагуй жодного файлу, зокрема docs/ai-log.md. Запусти .venv\Scripts\python.exe scripts/check.py (Windows) або .venv/bin/python scripts/check.py. Покажи повний вивід. Якщо є FAIL, поясни причину, але не виправляй.

## Очікувані файли
Нових файлів під контролем Git немає.

## Перевірка
Код виходу 0, RESULT: PASS

## Повідомлення про помилку
ERROR check: <перелік FAIL>
