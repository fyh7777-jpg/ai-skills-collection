---
name: clawmoat
description: >
  Bundle of 1 nested skills. skill: Real-time AI agent security scanner.
  Detects prompt injection, jailbreak attempts, credential/secret leaks, PII
  exposure, and dangerous tool calls. Activate Use when user needs clawmoat:
  open exactly one nested SKILL.md below.
version: 1.0.0
tags: [bundle, clawmoat]
trigger: clawmoat, skill
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# clawmoat — индекс бандла

Это **не один навык**, а пакет из 1 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй clawmoat.
[Задача; нужен вложенный навык: skill]
```

## Пример

### Вход
```
Используй clawmoat.
Нужно: skill.
```

### Выход
Открыт один вложенный SKILL.md из таблицы ниже; работа идёт по нему.

## Точки входа пакета

- `README.md` — точка входа пакета (README.md)

## Вложенные навыки

| Навык | Путь | Что делает |
|-------|------|------------|
| `skill` | `skill/SKILL.md` | Real-time AI agent security scanner. Detects prompt injection, jailbreak attempts, credential/secret leaks, PI |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `skill/SKILL.md` | Вложенный навык |
