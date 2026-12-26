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

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
```
Используй tasks.
[Опиши задачу и входные данные здесь.]
```

## Пример

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
### Вход
```
Используй tasks.
Реши задачу в области «tasks» по запросу ниже.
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
