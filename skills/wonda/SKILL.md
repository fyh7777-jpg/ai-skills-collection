---
name: wonda
description: >
  Bundle of 1 nested skills. wonda-cli: Using the Wonda CLI to generate
  images, videos, music, and audio from the terminal — plus LinkedIn, Reddit,
  and X/Twitter research and automation. Use when the Use when user needs
  wonda: open exactly one nested SKILL.md below.
version: 1.0.0
tags: [bundle, wonda]
trigger: wonda, wonda-cli
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# wonda — индекс бандла

Это **не один навык**, а пакет из 1 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй wonda.
[Задача; нужен вложенный навык: wonda-cli]
```

## Пример

### Вход
```
Используй wonda.
Нужно: wonda-cli.
```

### Выход
Открыт один вложенный SKILL.md из таблицы ниже; работа идёт по нему.

## Точки входа пакета

- `README.md` — точка входа пакета (README.md)

## Вложенные навыки

| Навык | Путь | Что делает |
|-------|------|------------|
| `wonda-cli` | `skills/wonda-cli/SKILL.md` | Using the Wonda CLI to generate images, videos, music, and audio from the terminal — plus LinkedIn, Reddit, an |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `skills/wonda-cli/SKILL.md` | Вложенный навык |
