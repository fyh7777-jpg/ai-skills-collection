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

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
```
Используй image-gen-edit.
[Опиши задачу и входные данные здесь.]
```

## Пример

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
### Вход
```
Используй image-gen-edit.
Реши задачу в области «image gen edit» по запросу ниже.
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
