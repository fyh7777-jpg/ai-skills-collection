---
name: dorothy
description: >
  Bundle index: 4 nested skills (component-refactoring,
  vercel-react-best-practices, web-design-guidelines, world-builder). Use when
  the user needs one of these skills or mentions dorothy: open exactly one
  nested SKILL.md from the table below.
version: 1.0.0
tags: [bundle, dorothy]
trigger: dorothy, component-refactoring, vercel-react-best-practices, web-design-guidelines, world-builder
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# dorothy — индекс бандла

Это **не один навык**, а пакет из 4 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй dorothy.
[Задача; нужен вложенный навык: component-refactoring]
```

## Пример

### Вход
```
Используй dorothy.
Нужно: component-refactoring.
```

### Выход
Открыт один вложенный SKILL.md из таблицы ниже; работа идёт по нему.

## Точки входа пакета

- `README.md` — точка входа пакета (README.md)
- `CLAUDE.md` — точка входа пакета (CLAUDE.md)

## Вложенные навыки

| Навык | Путь | Что делает |
|-------|------|------------|
| `component-refactoring` | `.agents/skills/component-refactoring/SKILL.md` | Refactor high-complexity React components in Dify frontend. Use when `pnpm analyze-component --json` shows com |
| `vercel-react-best-practices` | `.agents/skills/vercel-react-best-practices/SKILL.md` | React and Next.js performance optimization guidelines from Vercel Engineering. This skill should be used when  |
| `web-design-guidelines` | `.agents/skills/web-design-guidelines/SKILL.md` | Review UI code for Web Interface Guidelines compliance. Use when asked to "review my UI", "check accessibility |
| `world-builder` | `skills/world-builder/SKILL.md` | Create and manage generative game zones for Dorothy's Pokemon-style world. Use this skill when creating, updat |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `.agents/skills/component-refactoring/SKILL.md` | Вложенный навык |
| `.agents/skills/vercel-react-best-practices/SKILL.md` | Вложенный навык |
| `.agents/skills/web-design-guidelines/SKILL.md` | Вложенный навык |
| `skills/world-builder/SKILL.md` | Вложенный навык |
