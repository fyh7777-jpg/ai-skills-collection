---
name: agno-framework
description: >
  Bundle of 3 nested skills. code-review: Code review assistance with linting,
  style checking, and best git-workflow: Git workflow guidance for commits,
  branches, and pull system-info: Get system information using executable Use
  when user needs agno framework: open exactly one nested SKILL.md below.
version: 1.0.0
tags: [bundle, agno, framework]
trigger: agno-framework, code-review, git-workflow, system-info
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# agno-framework — индекс бандла

Это **не один навык**, а пакет из 3 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй agno-framework.
[Задача; нужен вложенный навык: code-review]
```

## Пример

### Вход
```
Используй agno-framework.
Нужно: code-review.
```

### Выход
Открыт один вложенный SKILL.md из таблицы ниже; работа идёт по нему.

## Точки входа пакета

- `README.md` — точка входа пакета (README.md)
- `AGENTS.md` — точка входа пакета (AGENTS.md)
- `CLAUDE.md` — точка входа пакета (CLAUDE.md)

## Вложенные навыки

| Навык | Путь | Что делает |
|-------|------|------------|
| `code-review` | `cookbook/02_agents/16_skills/sample_skills/code-review/SKILL.md` | Code review assistance with linting, style checking, and best practices |
| `git-workflow` | `cookbook/02_agents/16_skills/sample_skills/git-workflow/SKILL.md` | Git workflow guidance for commits, branches, and pull requests |
| `system-info` | `cookbook/05_agent_os/skills/sample_skills/system-info/SKILL.md` | Get system information using executable scripts |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `cookbook/02_agents/16_skills/sample_skills/code-review/SKILL.md` | Вложенный навык |
| `cookbook/02_agents/16_skills/sample_skills/git-workflow/SKILL.md` | Вложенный навык |
| `cookbook/05_agent_os/skills/sample_skills/system-info/SKILL.md` | Вложенный навык |
