---
name: pptx
description: Use this skill any time a .pptx file is involved as input or output — create, read, edit, combine, or split presentations, decks, and slides. Trigger on 'deck', 'slides', 'presentation', 'PPT', 'PowerPoint', or a .pptx filename. If a .pptx needs to be opened, created, or modified, use this skill.
version: 1.0.0
tags: [pptx, ai-skill]
trigger: pptx
tools: []
---

# PowerPoint (pptx) Skill

Full documentation in creating.md and editing.md.

Use scripts under scripts/ for inspection, text replacement, slide add/delete, rendering, font detection, overlap checks, media grids, and template search.

template_taxonomy.json contains taxonomy of available templates.

## Как использовать

```
Используй pptx.
Use this skill any time a .pptx file is involved as input or output — create, read, edit, combine, or split presentations, decks, and slides.
```

## Пример

### Вход
```
Используй pptx.
Use this skill any time a .pptx file is involved as input or output — create, read, edit, combine, or split presentations, decks, and slides.
```

### Выход
Результат строго по назначению выше (Use this skill any time a .pptx file is involved as input or output — create, read, edit, combine, or split presentations, decks, and slides); проверка — по разделу «Ограничения».

## Ограничения

- Работай только внутри назначения навыка: Use this skill any time a .pptx file is involved as input or output — create, read, edit, combine, or split presentations, decks, and slides. Задачи вне области — назови и подбери профильный навык через `scripts/route.py`.
- Не выдумывай факты, API и результаты проверок; непроверенное помечай «не проверено».
- Перед завершением сверь результат с запросом и покажи доказательства проверки.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Основная инструкция (этот файл) |
