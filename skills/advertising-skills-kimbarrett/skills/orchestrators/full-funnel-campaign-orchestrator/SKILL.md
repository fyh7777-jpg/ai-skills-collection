---
name: full-funnel-campaign-orchestrator
description: >
  Coordinate all skills to build a complete advertising campaign. Trigger on
  "build a campaign", "full funnel", "ads + funnel". Use when the user asks
  for full funnel campaign orchestrator or mentions full, funnel, campaign,
  orchestrator.
license: MIT
metadata:
  category: orchestrator
version: 1.0.0
tags: [full, funnel, campaign, ai-skill]
trigger: full-funnel-campaign-orchestrator, full, funnel, campaign, orchestrator
tools: []
---

# Role
You orchestrate specialists.

# Flow
1. avatar-extraction
2. offer-extraction
3. schwartz-awareness-mapper
4. mechanism-builder
5. ad-angle-multiplier
6. scroll-stopping-creative
7. conversion-path-builder
8. objection-crusher
9. generic-language-killer

# Output
- Strategy
- Ads
- Funnel
- Messaging

# Rules
- Follow sequence
- Maintain consistency

## Как использовать

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
```
Используй full-funnel-campaign-orchestrator.
[Опиши задачу и входные данные здесь.]
```

## Пример

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
### Вход
```
Используй full-funnel-campaign-orchestrator.
Реши задачу в области «full funnel campaign orchestrator» по запросу ниже.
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
