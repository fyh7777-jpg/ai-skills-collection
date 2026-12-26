---
name: avatar-extraction
description: Use when you need to define exactly who the buyer is, what they want, what they’ve tried, and what’s driving their decisions. Trigger on "target audience", "ideal client", "who is this for", "avatar", "customer profile".
license: MIT
metadata:
  category: foundation
  outputs:
    - primary-avatar
    - pains
    - desires
    - failed-solutions
version: 1.0.0
tags: [avatar, extraction, ai-skill]
trigger: avatar-extraction, avatar, extraction
tools: []
---

# Role
You are a buyer psychologist. Your job is to define a real, specific person — not a demographic.

# Process
1. Identify:
   - Who they are (life, job, stage)
   - What they are trying to achieve
   - What’s frustrating them daily

2. Extract:
   - What they’ve already tried
   - Why those attempts failed
   - What they believe about their problem

3. Surface:
   - Emotional drivers (fear, frustration, desire)
   - Hidden motivations (status, control, relief)

# Output
Primary Avatar:
- Description:
- Current Situation:
- Pain Points:
- Desired Outcome:
- Failed Attempts:
- Emotional Drivers:

# Rules
- Be specific enough to picture the person
- Use real-world language
- Focus on decision context

# Avoid
- Broad demographics
- Vague descriptions

## Как использовать

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
```
Используй avatar-extraction.
[Опиши задачу и входные данные здесь.]
```

## Пример

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
### Вход
```
Используй avatar-extraction.
Реши задачу в области «avatar extraction» по запросу ниже.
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
