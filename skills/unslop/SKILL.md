---
name: unslop
description: >
  Bundle index: 15 nested skills (unslop, unslop, unslop-commit, unslop-file,
  unslop-help, unslop-reasoning…). Use when the user needs one of these skills
  or mentions unslop: open exactly one nested SKILL.md from the table below.
version: 1.0.0
tags: [bundle, unslop]
trigger: unslop, unslop-commit, unslop-file, unslop-help, unslop-reasoning, unslop-review
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# unslop — индекс бандла

Это **не один навык**, а пакет из 15 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй unslop.
[Задача; нужен вложенный навык: unslop]
```

## Пример

### Вход
```
Используй unslop.
Нужно: unslop.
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
| `unslop` | `.cursor/skills/unslop/SKILL.md` | Humanize LLM output so it reads like a careful human wrote it. Subtracts AI-isms (sycophancy, tricolons, em-da |
| `unslop` | `.windsurf/skills/unslop/SKILL.md` | Humanize LLM output so it reads like a careful human wrote it. Subtracts AI-isms (sycophancy, tricolons, em-da |
| `unslop-commit` | `plugins/unslop/skills/unslop-commit/SKILL.md` | Rewrites commit messages so they sound like a careful human engineer wrote them. Strips AI/marketing slop ("co |
| `unslop-file` | `plugins/unslop/skills/unslop-file/SKILL.md` | Humanize natural-language memory files (CLAUDE.md, todos, preferences, docs) by removing AI-isms and adding bu |
| `unslop-help` | `plugins/unslop/skills/unslop-help/SKILL.md` | Quick-reference card for unslop modes, sub-skills, and slash commands. One-shot display, not a persistent mode |
| `unslop-reasoning` | `plugins/unslop/skills/unslop-reasoning/SKILL.md` | Strip AI-slop patterns from reasoning traces (chain-of-thought, extended thinking, agent decomposition) — not  |
| `unslop-review` | `plugins/unslop/skills/unslop-review/SKILL.md` | Rewrites code review comments so they read like a human teammate wrote them. Cuts corporate-AI throat-clearing |
| `unslop` | `plugins/unslop/skills/unslop/SKILL.md` | Humanize LLM output so it reads like a careful human wrote it. Subtracts AI-isms (sycophancy, tricolons, em-da |
| `unslop-commit` | `skills/unslop-commit/SKILL.md` | Rewrites commit messages so they sound like a careful human engineer wrote them. Strips AI/marketing slop ("co |
| `unslop-file` | `skills/unslop-file/SKILL.md` | Humanize natural-language memory files (CLAUDE.md, todos, preferences, docs) by removing AI-isms and adding bu |
| `unslop-help` | `skills/unslop-help/SKILL.md` | Quick-reference card for unslop modes, sub-skills, and slash commands. One-shot display, not a persistent mode |
| `unslop-reasoning` | `skills/unslop-reasoning/SKILL.md` | Strip AI-slop patterns from reasoning traces (chain-of-thought, extended thinking, agent decomposition) — not  |
| `unslop-review` | `skills/unslop-review/SKILL.md` | Rewrites code review comments so they read like a human teammate wrote them. Cuts corporate-AI throat-clearing |
| `unslop` | `skills/unslop/SKILL.md` | Humanize LLM output so it reads like a careful human wrote it. Subtracts AI-isms (sycophancy, tricolons, em-da |
| `unslop` | `unslop/SKILL.md` | Humanize natural-language memory files (CLAUDE.md, todos, preferences, docs) by removing AI-isms and adding bu |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `.cursor/skills/unslop/SKILL.md` | Вложенный навык |
| `.windsurf/skills/unslop/SKILL.md` | Вложенный навык |
| `plugins/unslop/skills/unslop-commit/SKILL.md` | Вложенный навык |
| `plugins/unslop/skills/unslop-file/SKILL.md` | Вложенный навык |
| `plugins/unslop/skills/unslop-help/SKILL.md` | Вложенный навык |
| `plugins/unslop/skills/unslop-reasoning/SKILL.md` | Вложенный навык |
| `plugins/unslop/skills/unslop-review/SKILL.md` | Вложенный навык |
| `plugins/unslop/skills/unslop/SKILL.md` | Вложенный навык |
| `skills/unslop-commit/SKILL.md` | Вложенный навык |
| `skills/unslop-file/SKILL.md` | Вложенный навык |
| `skills/unslop-help/SKILL.md` | Вложенный навык |
| `skills/unslop-reasoning/SKILL.md` | Вложенный навык |
| `skills/unslop-review/SKILL.md` | Вложенный навык |
| `skills/unslop/SKILL.md` | Вложенный навык |
| `unslop/SKILL.md` | Вложенный навык |
