---
name: git-init
description: Перевіряє репозиторій, оновлює .gitignore, показує стан Git.
agent: build-engineer
---

# git-init

## Передумови
Встановлено Git.

## Дії
Виконай git rev-parse --is-inside-work-tree. Якщо це не репозиторій, виконай git init. Додай у .gitignore відсутні рядки з шаблону skill project-scaffold без дублікатів. Покажи git status і git branch. Коміти та push не роби.

## Очікувані файли
.gitignore

## Перевірка
git status

## Повідомлення про помилку
ERROR git-init: <причина та спосіб виправлення>
