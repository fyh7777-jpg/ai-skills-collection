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

```
Используй onelife-gamedev.
Development skill for OneLife — tactical card/cube board game + HTML5 digital client (hexagonal map, 2v2/team/FFA modes).
```

## Пример

### Вход
```
Используй onelife-gamedev.
Development skill for OneLife — tactical card/cube board game + HTML5 digital client (hexagonal map, 2v2/team/FFA modes).
```

### Выход
Результат строго по назначению выше (Development skill for OneLife — tactical card/cube board game + HTML5 digital client (hexagonal map, 2v2/team/FFA modes)); проверка — по разделу «Ограничения».

## Ограничения

- Работай только внутри назначения навыка: Development skill for OneLife — tactical card/cube board game + HTML5 digital client (hexagonal map, 2v2/team/FFA modes). Задачи вне области — назови и подбери профильный навык через `scripts/route.py`.
- Не выдумывай факты, API и результаты проверок; непроверенное помечай «не проверено».
- Перед завершением сверь результат с запросом и покажи доказательства проверки.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Основная инструкция (этот файл) |
