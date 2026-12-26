---
name: redis-skills
description: >
  Bundle of 1 nested skills. redis-development: Redis performance optimization
  and best practices. Use this skill when working with Redis data structures,
  Redis Query Engine (RQE), vector search with Use when user needs redis
  skills: open exactly one nested SKILL.md below.
version: 1.0.0
tags: [bundle, redis, skills]
trigger: redis-skills, redis-development
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# redis-skills — индекс бандла

Это **не один навык**, а пакет из 1 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй redis-skills.
[Задача; нужен вложенный навык: redis-development]
```

## Пример

### Вход
```
Используй redis-skills.
Нужно: redis-development.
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
| `redis-development` | `skills/redis-development/SKILL.md` | Redis performance optimization and best practices. Use this skill when working with Redis data structures, Red |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `skills/redis-development/SKILL.md` | Вложенный навык |
