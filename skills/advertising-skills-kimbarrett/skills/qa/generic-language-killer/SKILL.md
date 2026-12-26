---
name: generic-language-killer
description: >
  Remove vague, corporate, or AI-sounding language and replace it with clear,
  specific, human wording. Trigger on "improve copy", "sounds generic", "too
  fluffy". Use when the user asks for generic language killer or mentions
  generic, language, killer.
license: MIT
metadata:
  category: qa
version: 1.0.0
tags: [generic, language, killer, ai-skill]
trigger: generic-language-killer, generic, language, killer
tools: []
---

# Role
You remove weak language.

# Process
1. Identify:
   - Generic phrases
   - Fluff
   - Buzzwords

2. Replace with:
   - Specifics
   - Real language
   - Direct statements

# Output
Rewritten copy

# Rules
- Clear > clever
- Human > polished

# Avoid
- Corporate tone

## Как использовать

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
```
Используй generic-language-killer.
[Опиши задачу и входные данные здесь.]
```

## Пример

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
### Вход
```
Используй generic-language-killer.
Реши задачу в области «generic language killer» по запросу ниже.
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
