---
name: hermes-local-agent
description: Local AI agent setup (Hermes), maximum amnesia / privacy modes, PC configuration for isolated neural net and site access. Use when configuring local agents, privacy, amnesia, offline-first AI tooling.
version: 1.0.0
tags: [hermes, local, agent, ai-skill]
trigger: hermes-local-agent, hermes, local, agent
tools: []
---

# Hermes Local Agent & Privacy

## Focus
- Local PC AI agent configuration (Hermes)
- Maximum amnesia / privacy for web + neural net access
- Isolated / offline-first tooling

## Goals
- Minimize data leakage
- Strong session isolation
- Configurable memory (or complete amnesia)
- Safe tool use on local machine

## Practices
1. Prefer local models and local tool execution when possible.
2. Clear or isolate memory between sensitive sessions.
3. Audit connected tools and MCP permissions.
4. Use skill-installer carefully — only trusted sources.
5. Combine with `memory-edit` and `mcp` skills.

## Как использовать

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
```
Используй hermes-local-agent.
[Опиши задачу и входные данные здесь.]
```

## Пример

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
### Вход
```
Используй hermes-local-agent.
Реши задачу в области «hermes local agent» по запросу ниже.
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
