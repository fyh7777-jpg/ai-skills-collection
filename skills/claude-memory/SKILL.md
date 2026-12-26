---
name: claude-memory
description: >
  Bundle index: 0 nested skills (). Use when the user needs one of these
  skills or mentions claude memory: open exactly one nested SKILL.md from the
  table below.
version: 1.0.0
tags: [bundle, claude, memory]
trigger: claude-memory
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# claude-memory — индекс бандла

Это **не один навык**, а пакет из 0 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй claude-memory.
[Задача; нужен вложенный навык: —]
```

## Пример

### Вход
```
Используй claude-memory.
Нужно: вложенный навык.
```

### Выход
Открыт один вложенный SKILL.md из таблицы ниже; работа идёт по нему.

## Точки входа пакета

- `README.md` — точка входа пакета (README.md)

## Вложенные навыки

| Навык | Путь | Что делает |
|-------|------|------------|


## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |

