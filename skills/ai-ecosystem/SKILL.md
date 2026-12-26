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

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
```
Используй ai-ecosystem.
[Опиши задачу и входные данные здесь.]
```

## Пример

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
### Вход
```
Используй ai-ecosystem.
Реши задачу в области «ai ecosystem» по запросу ниже.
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
