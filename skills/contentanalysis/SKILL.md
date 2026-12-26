---
name: contentanalysis
description: Content extraction and analysis — wisdom extraction from videos, podcasts, articles, and YouTube. USE WHEN extract wisdom, content analysis, analyze content, insight report, analyze video, analyze podcast, extract insights, key takeaways, what did I miss, extract from YouTube.
version: 1.0.0
tags: [contentanalysis, ai-skill]
trigger: contentanalysis
tools: []
---

# ContentAnalysis

Unified skill for content extraction and analysis workflows.

## Workflow Routing

| Request Pattern | Route To |
|---|---|
| Extract wisdom, content analysis, insight report, analyze content | `extract-wisdom/SKILL.md` |

## Как использовать

```
Используй contentanalysis.
Content extraction and analysis — wisdom extraction from videos, podcasts, articles, and YouTube.
```

## Пример

### Вход
```
Используй contentanalysis.
Content extraction and analysis — wisdom extraction from videos, podcasts, articles, and YouTube.
```

### Выход
Результат строго по назначению выше (Content extraction and analysis — wisdom extraction from videos, podcasts, articles, and YouTube); проверка — по разделу «Ограничения».

## Ограничения

- Работай только внутри назначения навыка: Content extraction and analysis — wisdom extraction from videos, podcasts, articles, and YouTube. Задачи вне области — назови и подбери профильный навык через `scripts/route.py`.
- Не выдумывай факты, API и результаты проверок; непроверенное помечай «не проверено».
- Перед завершением сверь результат с запросом и покажи доказательства проверки.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Основная инструкция (этот файл) |
| `(подкаталоги)/` | Вложенные поднавыки (1): `extract-wisdom` |
