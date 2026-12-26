---
name: onelife-gamedev
description: Development skill for OneLife — tactical card/cube board game + HTML5 digital client (hexagonal map, 2v2/team/FFA modes). Use for game rules, mechanics, hex grid logic, timers, artifacts, AI opponents, digital client, site (Next.js), assets and playtesting.
version: 1.0.0
tags: [onelife, gamedev, ai-skill]
trigger: onelife-gamedev, onelife, gamedev
tools: []
---

# OneLife Game Development

## Project Overview
- **Board game**: Тактическая карточно-кубовая настольная игра (MindCraft Studio)
- **Digital client**: HTML5 / TypeScript, hexagonal map, 2v2
- **Site**: Next.js 16 + React 19 + Tailwind (`onelifegame` repo)
- **Main mono**: `OneLife` repo (game + site + docs + rvos + assets)

## Key Mechanics
- Hexagonal map
- Modes: team / FFA / 2v2
- Timers, artifacts
- AI opponents
- Card + cube tactics

## Repositories
- `fyh7777-jpg/OneLife` — main (game, docs, assets, rvos)
- `fyh7777-jpg/onelifegame` — official website (Next.js)
- `fyh7777-jpg/OneLife-play` — digital client + public mirror

## When working on OneLife
1. Prefer existing structure in `OneLife` and `onelifegame`.
2. Keep Russian + English docs consistent.
3. Digital client should stay lightweight (HTML5/TS).
4. Generate OG images / brand assets via image-gen-edit + color skills.
5. Playtest notes go into `playtest/` or `reports/`.

## Common Tasks
- Update rules / CHANGELOG
- Hex pathfinding / placement logic
- Card balance
- Site pages (Next.js App Router)
- Media kit / promotional assets

## Как использовать

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
```
Используй onelife-gamedev.
[Опиши задачу и входные данные здесь.]
```

## Пример

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
### Вход
```
Используй onelife-gamedev.
Реши задачу в области «onelife gamedev» по запросу ниже.
```

### Выход
Результат строго по назначению выше; перед сдачей — проверка по критериям из раздела «Ограничения».

## Ограничения

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
- Работай только внутри назначения выше; задачи вне области — назови и предложи профильный навык (см. `CATALOG.md`), не делай молча.
- Не выдумывай факты, API и результаты проверок; непроверенное помечай «не проверено».
- Перед завершением сверь результат с запросом и покажи доказательства проверки.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Основная инструкция (этот файл) |
