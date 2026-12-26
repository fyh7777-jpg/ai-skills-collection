---
name: obsidian-skills
description: >
  Bundle index: 5 nested skills (defuddle, json-canvas, obsidian-bases,
  obsidian-cli, obsidian-markdown). Use when the user needs one of these
  skills or mentions obsidian skills: open exactly one nested SKILL.md from
  the table below.
version: 1.0.0
tags: [bundle, obsidian, skills]
trigger: obsidian-skills, defuddle, json-canvas, obsidian-bases, obsidian-cli, obsidian-markdown
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# obsidian-skills — индекс бандла

Это **не один навык**, а пакет из 5 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй obsidian-skills.
[Задача; нужен вложенный навык: defuddle]
```

## Пример

### Вход
```
Используй obsidian-skills.
Нужно: defuddle.
```

### Выход
Открыт один вложенный SKILL.md из таблицы ниже; работа идёт по нему.

## Точки входа пакета

- `README.md` — точка входа пакета (README.md)

## Вложенные навыки

| Навык | Путь | Что делает |
|-------|------|------------|
| `defuddle` | `skills/defuddle/SKILL.md` | Extract clean markdown content from web pages using Defuddle CLI, removing clutter and navigation to save toke |
| `json-canvas` | `skills/json-canvas/SKILL.md` | Create and edit JSON Canvas files (.canvas) with nodes, edges, groups, and connections. Use when working with  |
| `obsidian-bases` | `skills/obsidian-bases/SKILL.md` | Create and edit Obsidian Bases (.base files) with views, filters, formulas, and summaries. Use when working wi |
| `obsidian-cli` | `skills/obsidian-cli/SKILL.md` | Interact with Obsidian vaults using the Obsidian CLI to read, create, search, and manage notes, tasks, propert |
| `obsidian-markdown` | `skills/obsidian-markdown/SKILL.md` | Create and edit Obsidian Flavored Markdown with wikilinks, embeds, callouts, properties, and other Obsidian-sp |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `skills/defuddle/SKILL.md` | Вложенный навык |
| `skills/json-canvas/SKILL.md` | Вложенный навык |
| `skills/obsidian-bases/SKILL.md` | Вложенный навык |
| `skills/obsidian-cli/SKILL.md` | Вложенный навык |
| `skills/obsidian-markdown/SKILL.md` | Вложенный навык |
