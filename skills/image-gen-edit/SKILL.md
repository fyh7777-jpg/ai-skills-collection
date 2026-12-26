---
name: image-gen-edit
description: AI image generation and editing via Grok Imagine tools (create_image, edit). Use for generating new images from prompts, editing existing images, combining images, restyling, removing backgrounds, or any visual creation/editing request.
version: 1.0.0
tags: [image, gen, edit, ai-skill]
trigger: image-gen-edit, image, gen, edit
tools: []
---

# Image Generation & Editing (Grok Imagine)

Use the `create_image` tool for all image generation and editing requests.

- Text-to-image: prompt only
- Edit: pass existing image path/id in `images`
- Combine: up to 4 images
- Aspect ratios: 1:1, 16:9, 9:16, 2:3, 3:2, auto

Always follow the tool schema. Never invent image URLs.

## Как использовать

```
Используй image-gen-edit.
AI image generation and editing via Grok Imagine tools (create_image, edit).
```

## Пример

### Вход
```
Используй image-gen-edit.
AI image generation and editing via Grok Imagine tools (create_image, edit).
```

### Выход
Результат строго по назначению выше (AI image generation and editing via Grok Imagine tools (create_image, edit)); проверка — по разделу «Ограничения».

## Ограничения

- Работай только внутри назначения навыка: AI image generation and editing via Grok Imagine tools (create_image, edit). Задачи вне области — назови и подбери профильный навык через `scripts/route.py`.
- Не выдумывай факты, API и результаты проверок; непроверенное помечай «не проверено».
- Перед завершением сверь результат с запросом и покажи доказательства проверки.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Основная инструкция (этот файл) |
