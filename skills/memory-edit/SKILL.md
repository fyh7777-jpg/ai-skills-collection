---
name: memory-edit
description: Online memory edit policy for deciding what to store, update, or delete in a user's memory.md file. Consult this skill whenever the user shares personal facts, preferences, or life updates that may warrant a memory write, or when the user explicitly asks to remember, update, correct, or forget something. Do not consult this skill for general knowledge questions, factual lookups, roleplay or fictional scenarios, jokes or sarcasm involving personal details, hypothetical statements, or conversations where the user is not sincerely sharing or referencing their own personal information.
user-invocable: false
version: 1.0.0
tags: [memory, edit, ai-skill]
trigger: memory-edit, memory, edit
tools: []
---

# Memory Retention Policy

## Store — Durable personal facts
Identity, relationships, location, health constraints, work/education, goals, preferences, hobbies, cultural identity, vehicles, living situation, milestones, general financial context.

## Do NOT Store
Ephemeral states, world knowledge, third-party info unrelated to user, hypotheticals, jokes, illegal/harmful content, credentials (passwords, API keys, SSNs, card numbers).

## Format
One fact per entry, short phrases, always include date: `- Lives in Austin [2025-03-25]`

## Rules
Check for duplicates before writing. Add new durable facts. Replace when fact changed. Delete on explicit request (hard delete).

## Как использовать

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
```
Используй memory-edit.
[Опиши задачу и входные данные здесь.]
```

## Пример

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
### Вход
```
Используй memory-edit.
Реши задачу в области «memory edit» по запросу ниже.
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
