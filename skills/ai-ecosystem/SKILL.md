---
name: ai-ecosystem
description: Overview and orchestration of the personal AI ecosystem (skills collection, agents, local Hermes, EKOS, project-specific skills). Use for high-level planning, connecting systems, and maintaining the skill library.
version: 1.0.0
tags: [ai, ecosystem, ai-skill]
trigger: ai-ecosystem, ai, ecosystem
tools: []
---

# AI Ecosystem Hub

Central skill for the personal AI system.

## Components
- **ai-skills-collection** — main public library (100+ skills)
- **Local Grok bundled skills** — docx, pptx, xlsx, pdf, ffmpeg, color...
- **Project skills**: onelife-gamedev, ekos-rvos, hermes-local-agent
- **Agents**: coding-agent, agency-agents, orchestrator patterns
- **Infrastructure**: mcp, tasks, skill-creator, skill-installer

## Maintenance
1. Keep catalog.json up to date.
2. Prefer adding specialized project skills over bloating general ones.
3. Private project repos stay private; public skills go to ai-skills-collection.

## Как использовать

```
Используй ai-ecosystem.
Overview and orchestration of the personal AI ecosystem (skills collection, agents, local Hermes, EKOS, project-specific skills).
```

## Пример

### Вход
```
Используй ai-ecosystem.
Overview and orchestration of the personal AI ecosystem (skills collection, agents, local Hermes, EKOS, project-specific skills).
```

### Выход
Результат строго по назначению выше (Overview and orchestration of the personal AI ecosystem (skills collection, agents, local Hermes, EKOS, project-specific skills)); проверка — по разделу «Ограничения».

## Ограничения

- Работай только внутри назначения навыка: Overview and orchestration of the personal AI ecosystem (skills collection, agents, local Hermes, EKOS, project-specific skills). Задачи вне области — назови и подбери профильный навык через `scripts/route.py`.
- Не выдумывай факты, API и результаты проверок; непроверенное помечай «не проверено».
- Перед завершением сверь результат с запросом и покажи доказательства проверки.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Основная инструкция (этот файл) |
