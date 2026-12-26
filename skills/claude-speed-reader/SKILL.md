---
name: claude-speed-reader
description: >
  Bundle of 1 nested skills. speed: Launch RSVP speed reader for text. Use
  when the user asks for speed or mentions Use when user needs claude speed
  reader: open exactly one nested SKILL.md below.
version: 1.0.0
tags: [bundle, claude, speed]
trigger: claude-speed-reader, speed
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# claude-speed-reader — индекс бандла

Это **не один навык**, а пакет из 1 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй claude-speed-reader.
[Задача; нужен вложенный навык: speed]
```

## Пример

### Вход
```
Используй claude-speed-reader.
Нужно: speed.
```

### Выход
Открыт один вложенный SKILL.md из таблицы ниже; работа идёт по нему.

## Точки входа пакета

- `README.md` — точка входа пакета (README.md)

## Вложенные навыки

| Навык | Путь | Что делает |
|-------|------|------------|
| `speed` | `.claude/skills/speed/SKILL.md` | Launch RSVP speed reader for text. Use when the user asks for speed or mentions speed. |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `.claude/skills/speed/SKILL.md` | Вложенный навык |
