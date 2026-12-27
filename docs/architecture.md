# Архітектура

## Задача агента
Відтворювано створити проєкт Hello World, скласти його, протестувати, налаштувати CI та перевірити результат.

## Файли та ролі
| Файл | Роль |
|---|---|
| .github/agents/build-engineer.agent.md | manifest |
| .github/skills/*/SKILL.md | skills |
| .github/prompts/*.prompt.md | commands |
| .github/prompts/init.prompt.md | orchestrator |

## Commands і skills
| Command | Skill | Результат і дані для наступного кроку |
|---|---|---|
| git-init | немає | репозиторій, .gitignore |
| create-project | project-scaffold | src/hello.py, скрипти запуску |
| create-build | build-and-test | тести, ci.sh, ci.bat, check.py, dist/ |
| create-actions | github-actions | ci.yml, що викликає ci.sh, ci.bat |
| check | немає | звіт PASS або FAIL |
| lab-init | усі | таблиця результатів |

Orchestrator `init` запускається як `/lab-init`, щоб уникнути конфлікту з вбудованою командою VS Code.

## Обробка помилок
Оркестратор перевіряє кожен крок, при невдачі зупиняється і повідомляє крок та причину.

## CI для macOS
У GitHub Actions runner `macos-latest` може залишити job у черзі без доступного виконання. Тому матриця CI використовує конкретний Intel runner `macos-15-intel`.

## Відповідність структурі з методички
Замість CMakeLists.txt для Python використано requirements.txt, ci.sh та ci.bat.
