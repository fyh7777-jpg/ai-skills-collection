---
name: color
description: Color science, palette generation, contrast checking (WCAG), color vision deficiency simulation, and image color audit. Use for accessible design, brand palettes, contrast ratios, CVD simulation, and extracting dominant colors from images.
version: 1.0.0
tags: [color, ai-skill]
trigger: color
tools: []
---

# Color Skill

Scripts available under scripts/:
- generate_palette.py
- check_contrast.py
- simulate_cvd.py
- extract_colors.py
- audit_image.py

Use for WCAG contrast, accessible color systems, and brand palette work.

## Как использовать

```
Используй color.
Color science, palette generation, contrast checking (WCAG), color vision deficiency simulation, and image color audit.
```

## Пример

### Вход
```
Используй color.
Color science, palette generation, contrast checking (WCAG), color vision deficiency simulation, and image color audit.
```

### Выход
Результат строго по назначению выше (Color science, palette generation, contrast checking (WCAG), color vision deficiency simulation, and image color audit); проверка — по разделу «Ограничения».

## Ограничения

- Работай только внутри назначения навыка: Color science, palette generation, contrast checking (WCAG), color vision deficiency simulation, and image color audit. Задачи вне области — назови и подбери профильный навык через `scripts/route.py`.
- Не выдумывай факты, API и результаты проверок; непроверенное помечай «не проверено».
- Перед завершением сверь результат с запросом и покажи доказательства проверки.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Основная инструкция (этот файл) |
