---
name: nutrient-agent-skill
description: >
  Bundle of 1 nested skills. nutrient-document-processing: Process documents
  with Nutrient DWS. Use when the user wants to generate PDFs from HTML or
  URLs, convert Office/images/PDFs, assemble or split packets, OCR Use when
  user needs nutrient agent skill: open exactly one nested SKILL.md below.
version: 1.0.0
tags: [bundle, nutrient, agent]
trigger: nutrient-agent-skill, nutrient-document-processing
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# nutrient-agent-skill — индекс бандла

Это **не один навык**, а пакет из 1 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй nutrient-agent-skill.
[Задача; нужен вложенный навык: nutrient-document-processing]
```

## Пример

### Вход
```
Используй nutrient-agent-skill.
Нужно: nutrient-document-processing.
```

### Выход
Открыт один вложенный SKILL.md из таблицы ниже; работа идёт по нему.

## Точки входа пакета

- `README.md` — точка входа пакета (README.md)

## Вложенные навыки

| Навык | Путь | Что делает |
|-------|------|------------|
| `nutrient-document-processing` | `nutrient-document-processing/SKILL.md` | Process documents with Nutrient DWS. Use when the user wants to generate PDFs from HTML or URLs, convert Offic |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `nutrient-document-processing/SKILL.md` | Вложенный навык |
