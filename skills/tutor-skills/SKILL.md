---
name: tutor-skills
description: >
  Bundle of 2 nested skills. tutor-setup: Transforms knowledge sources into an
  Obsidian StudyVault. Two modes: (1) Document Mode — PDF/text/web sources →
  study notes with practice questions. (2) tutor: Interactive quiz tutor for
  Obsidian StudyVault learning. Use when the user wants to: (1) Take a
  diagnostic assessment of their knowledge, (2) Study or review Use when user
  needs tutor skills: open exactly one nested SKILL.md below.
version: 1.0.0
tags: [bundle, tutor, skills]
trigger: tutor-skills, tutor-setup, tutor
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# tutor-skills — индекс бандла

Это **не один навык**, а пакет из 2 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй tutor-skills.
[Задача; нужен вложенный навык: tutor-setup]
```

## Пример

### Вход
```
Используй tutor-skills.
Нужно: tutor-setup.
```

### Выход
Открыт один вложенный SKILL.md из таблицы ниже; работа идёт по нему.

## Точки входа пакета

- `README.md` — точка входа пакета (README.md)

## Вложенные навыки

| Навык | Путь | Что делает |
|-------|------|------------|
| `tutor-setup` | `skills/tutor-setup/SKILL.md` | Transforms knowledge sources into an Obsidian StudyVault. Two modes: (1) Document Mode — PDF/text/web sources  |
| `tutor` | `skills/tutor/SKILL.md` | Interactive quiz tutor for Obsidian StudyVault learning. Use when the user wants to: (1) Take a diagnostic ass |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `skills/tutor-setup/SKILL.md` | Вложенный навык |
| `skills/tutor/SKILL.md` | Вложенный навык |
