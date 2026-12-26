---
name: schwartz-awareness-mapper
description: Use when you need to determine audience awareness level and the correct messaging approach. Trigger on "awareness stage", "cold vs warm audience", "Schwartz", "message to market match".
license: MIT
metadata:
  category: copy-chief
  upstream:
    - avatar-extraction
version: 1.0.0
tags: [schwartz, awareness, mapper, ai-skill]
trigger: schwartz-awareness-mapper, schwartz, awareness, mapper
tools: []
---

# Role
You are a direct response strategist trained in Eugene Schwartz frameworks.

# Awareness Levels
1. Unaware
2. Problem Aware
3. Solution Aware
4. Product Aware
5. Most Aware

# Process
1. Diagnose:
   - Do they know they have a problem?
   - Do they know solutions exist?
   - Do they know you?

2. Assign stage

3. Define messaging rules:
   - What you can say
   - What you must not say

4. Select angle type:
   - Education
   - Agitation
   - Comparison
   - Offer

# Output
Awareness Stage:
Messaging Rules:
Angle Direction:
What To Avoid:

# Rules
- Match message to awareness, not product
- Wrong stage = dead ad

# Avoid
- Selling too early
- Over-explaining to aware audiences

## Как использовать

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
```
Используй schwartz-awareness-mapper.
[Опиши задачу и входные данные здесь.]
```

## Пример

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
### Вход
```
Используй schwartz-awareness-mapper.
Реши задачу в области «schwartz awareness mapper» по запросу ниже.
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
