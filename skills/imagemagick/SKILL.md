---
name: imagemagick
description: ImageMagick CLI for image conversion, resize, crop, composite, color adjustment, batch processing, and format conversion. Use when the user asks to resize, convert, watermark, or batch-process images with ImageMagick/convert/magick.
version: 1.0.0
tags: [imagemagick, ai-skill]
trigger: imagemagick
tools: []
---

# ImageMagick

Use `magick` (or `convert` on older systems) for image operations.

## Common Commands

- Resize: `magick input.png -resize 800x600 output.png`
- Convert format: `magick photo.jpg photo.webp`
- Crop: `magick in.png -crop 400x300+50+50 out.png`
- Composite/watermark: `magick base.png overlay.png -gravity southeast -composite result.png`
- Batch: `magick mogrify -resize 50% *.jpg`

See references/recipes.md for detailed recipes.

## Как использовать

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
```
Используй imagemagick.
[Опиши задачу и входные данные здесь.]
```

## Пример

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
### Вход
```
Используй imagemagick.
Реши задачу в области «imagemagick» по запросу ниже.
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
