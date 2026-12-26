---
name: tasks
description: Use this skill when the user asks to create, modify, update, view, delete, pause, or resume scheduled tasks or reminders. Also use when the user asks about task results, wants to check what tasks are running, or asks 'what tasks do I have?'. Triggers on 'create a reminder', 'schedule a task', 'remind me every', 'check my tasks', 'update task', 'edit task', 'change task', 'delete task', 'pause task', 'task results', 'what did my task find', or any request involving recurring automated Grok actions.
version: 1.0.0
tags: [tasks, ai-skill]
trigger: tasks
tools: []
---

# Task Management

Use connected tools: task_create, task_list, task_update, task_pause, task_delete, task_get_results via call_connected_tool / search_connected_tools.

Cadence uses RRULE (e.g. RRULE:FREQ=DAILY, RRULE:FREQ=WEEKLY;BYDAY=MO).
Default time 09:00, user's timezone.

## Как использовать

```
Используй tasks.
Use this skill when the user asks to create, modify, update, view, delete, pause, or resume scheduled tasks or reminders.
```

## Пример

### Вход
```
Используй tasks.
Use this skill when the user asks to create, modify, update, view, delete, pause, or resume scheduled tasks or reminders.
```

### Выход
Результат строго по назначению выше (Use this skill when the user asks to create, modify, update, view, delete, pause, or resume scheduled tasks or reminders); проверка — по разделу «Ограничения».

## Ограничения

- Работай только внутри назначения навыка: Use this skill when the user asks to create, modify, update, view, delete, pause, or resume scheduled tasks or reminders. Задачи вне области — назови и подбери профильный навык через `scripts/route.py`.
- Не выдумывай факты, API и результаты проверок; непроверенное помечай «не проверено».
- Перед завершением сверь результат с запросом и покажи доказательства проверки.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Основная инструкция (этот файл) |
