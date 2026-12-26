---
name: vexor
description: >
  Bundle of 1 nested skills. vexor-cli: Semantic file discovery via `vexor`.
  Use whenever locating where something is implemented/loaded/defined in a
  medium or large repo, or when the file location Use when user needs vexor:
  open exactly one nested SKILL.md below.
version: 1.0.0
tags: [bundle, vexor]
trigger: vexor, vexor-cli
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# vexor — индекс бандла

Это **не один навык**, а пакет из 1 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй vexor.
[Задача; нужен вложенный навык: vexor-cli]
```

## Пример

### Вход
```
Используй vexor.
Нужно: vexor-cli.
```

### Выход
Открыт один вложенный SKILL.md из таблицы ниже; работа идёт по нему.

## Точки входа пакета

- `README.md` — точка входа пакета (README.md)
- `AGENTS.md` — точка входа пакета (AGENTS.md)

## Вложенные навыки

| Навык | Путь | Что делает |
|-------|------|------------|
| `vexor-cli` | `plugins/vexor/skills/vexor-cli/SKILL.md` | Semantic file discovery via `vexor`. Use whenever locating where something is implemented/loaded/defined in a  |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `plugins/vexor/skills/vexor-cli/SKILL.md` | Вложенный навык |
