---
name: create-actions
description: Створює CI workflow через skill github-actions.
agent: build-engineer
---

# create-actions

## Передумови
Є ci.sh і ci.bat.

## Дії
Прочитай .github/skills/github-actions/SKILL.md і застосуй його.

## Очікувані файли
.github/workflows/ci.yml

## Перевірка
Перевір, що YAML коректний і матриця містить три ОС.

## Повідомлення про помилку
ERROR create-actions: <причина та спосіб виправлення>
