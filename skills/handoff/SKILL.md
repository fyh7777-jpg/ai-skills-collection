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

```
Используй handoff.
[Что делали в этой сессии / что передать следующему агенту]
```

Шаги: если `HANDOFF.md` в проекте уже есть — сначала прочитай его; затем запиши **Goal / Current Progress / What Worked / What Didn't Work / Next Steps** в `HANDOFF.md` в корне проекта и сообщи пользователю путь к файлу.

## Пример

### Вход
```
Используй handoff.
Сессия по фиче X окончена, дальше продолжит свежий агент.
```

### Выход
Обновлённый `HANDOFF.md` (цель, прогресс, что сработало и что нет, следующие шаги) + путь к файлу.

## Ограничения

- Результат навыка — только handoff-документ, а не код и не новая реализация.
- Не выдумывай прогресс и решения: фиксируй только фактически сделанное и проверенное.
- Секреты и токены в HANDOFF.md не записывай.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Основная инструкция (этот файл) |
| `HANDOFF.md` (в корне проекта) | Выходной документ передачи контекста |
