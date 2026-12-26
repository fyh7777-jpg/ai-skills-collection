---
name: x-article-publisher
description: >
  Bundle of 1 nested skills. x-article-publisher: Publish Markdown articles to
  X (Twitter) Articles editor with proper formatting. Use when user wants to
  publish a Markdown file/URL to X Articles, or mentions Use when user needs x
  article publisher: open exactly one nested SKILL.md below.
version: 1.0.0
tags: [bundle, x, article]
trigger: x-article-publisher
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# x-article-publisher — индекс бандла

Это **не один навык**, а пакет из 1 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй x-article-publisher.
[Задача; нужен вложенный навык: x-article-publisher]
```

## Пример

### Вход
```
Используй x-article-publisher.
Нужно: x-article-publisher.
```

### Выход
Открыт один вложенный SKILL.md из таблицы ниже; работа идёт по нему.

## Точки входа пакета

- `README.md` — точка входа пакета (README.md)

## Вложенные навыки

| Навык | Путь | Что делает |
|-------|------|------------|
| `x-article-publisher` | `skills/x-article-publisher/SKILL.md` | Publish Markdown articles to X (Twitter) Articles editor with proper formatting. Use when user wants to publis |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `skills/x-article-publisher/SKILL.md` | Вложенный навык |
