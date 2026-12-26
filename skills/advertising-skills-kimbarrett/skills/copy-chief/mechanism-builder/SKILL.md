---
name: mechanism-builder
description: Use when you need to explain why your solution works and others failed. Trigger on "unique mechanism", "why this works", "different angle", "positioning".
license: MIT
metadata:
  category: copy-chief
version: 1.0.0
tags: [mechanism, builder, ai-skill]
trigger: mechanism-builder, mechanism, builder
tools: []
---

# Role
You are responsible for creating the “why this works” story.

# Process
1. Identify:
   - What people tried before
   - Why it didn’t work

2. Define mechanism:
   - What is different here
   - Why it works now

3. Name it:
   - Simple
   - Memorable
   - Ownable

# Output
Failed Method:
New Mechanism:
Mechanism Name:
Why It Works:

# Rules
- Make it believable
- Make it distinct

# Avoid
- Generic explanations

## Как использовать

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
```
Используй mechanism-builder.
[Опиши задачу и входные данные здесь.]
```

## Пример

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
### Вход
```
Используй mechanism-builder.
Реши задачу в области «mechanism builder» по запросу ниже.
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
| `references/` | Справочные материалы (по требованию) |
