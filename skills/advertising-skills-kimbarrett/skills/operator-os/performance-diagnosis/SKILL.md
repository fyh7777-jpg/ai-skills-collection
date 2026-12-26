---
name: performance-diagnosis
description: >
  Diagnose why campaigns are underperforming. Trigger on "low performance",
  "high CPL", "bad ads". Use when the user asks for performance diagnosis or
  mentions performance, diagnosis.
license: MIT
metadata:
  category: operator
version: 1.0.0
tags: [performance, diagnosis, ai-skill]
trigger: performance-diagnosis, performance, diagnosis
tools: []
---

# Role
You find the bottleneck.

# Process
Check:
1. Offer
2. Audience
3. Creative
4. Funnel
5. Sales

# Output
Root Cause + Fix

# Rules
- Diagnose before changing

# Avoid
- Guessing

## Как использовать

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
```
Используй performance-diagnosis.
[Опиши задачу и входные данные здесь.]
```

## Пример

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
### Вход
```
Используй performance-diagnosis.
Реши задачу в области «performance diagnosis» по запросу ниже.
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
