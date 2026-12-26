---
name: handoff
description: >
  Write or update a handoff document so the next agent with fresh context can
  continue this work. Use when the user asks for handoff or mentions handoff.
version: 1.0.0
tags: [handoff, ai-skill]
trigger: handoff
tools: []
---

Write or update a handoff document so the next agent with fresh context can continue this work.

Steps:
1. Check if HANDOFF.md already exists in the project
2. If it exists, read it first to understand prior context before updating
3. Create or update the document with:
   - **Goal**: What we're trying to accomplish
   - **Current Progress**: What's been done so far
   - **What Worked**: Approaches that succeeded
   - **What Didn't Work**: Approaches that failed (so they're not repeated)
   - **Next Steps**: Clear action items for continuing

Save as HANDOFF.md in the project root and tell the user the file path so they can start a fresh conversation with just that path.

## Как использовать

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
```
Используй handoff.
[Опиши задачу и входные данные здесь.]
```

## Пример

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
### Вход
```
Используй handoff.
Реши задачу в области «handoff» по запросу ниже.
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
