---
name: ui-skills-ibelick
description: >
  Bundle index: 4 nested skills (baseline-ui, fixing-accessibility,
  fixing-metadata, fixing-motion-performance). Use when the user needs one of
  these skills or mentions ui skills ibelick: open exactly one nested SKILL.md
  from the table below.
version: 1.0.0
tags: [bundle, ui, skills]
trigger: ui-skills-ibelick, baseline-ui, fixing-accessibility, fixing-metadata, fixing-motion-performance
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# ui-skills-ibelick — индекс бандла

Это **не один навык**, а пакет из 4 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй ui-skills-ibelick.
[Задача; нужен вложенный навык: baseline-ui]
```

## Пример

### Вход
```
Используй ui-skills-ibelick.
Нужно: baseline-ui.
```

### Выход
Открыт один вложенный SKILL.md из таблицы ниже; работа идёт по нему.

## Точки входа пакета

- `README.md` — точка входа пакета (README.md)

## Вложенные навыки

| Навык | Путь | Что делает |
|-------|------|------------|
| `baseline-ui` | `skills/baseline-ui/SKILL.md` | Validates animation durations, enforces typography scale, checks component accessibility, and prevents layout  |
| `fixing-accessibility` | `skills/fixing-accessibility/SKILL.md` | Audit and fix HTML accessibility issues including ARIA labels, keyboard navigation, focus management, color co |
| `fixing-metadata` | `skills/fixing-metadata/SKILL.md` | Audit and fix HTML metadata including page titles, meta descriptions, canonical URLs, Open Graph tags, Twitter |
| `fixing-motion-performance` | `skills/fixing-motion-performance/SKILL.md` | Audit and fix animation performance issues including layout thrashing, compositor properties, scroll-linked mo |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `skills/baseline-ui/SKILL.md` | Вложенный навык |
| `skills/fixing-accessibility/SKILL.md` | Вложенный навык |
| `skills/fixing-metadata/SKILL.md` | Вложенный навык |
| `skills/fixing-motion-performance/SKILL.md` | Вложенный навык |
