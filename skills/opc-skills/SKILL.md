---
name: opc-skills
description: >
  Bundle index: 12 nested skills (add-new-opc-skill, archive, banner-creator,
  domain-hunter, logo-creator, nanobanana…). Use when the user needs one of
  these skills or mentions opc skills: open exactly one nested SKILL.md from
  the table below.
version: 1.0.0
tags: [bundle, opc, skills]
trigger: >
  opc-skills, add-new-opc-skill, archive, banner-creator, domain-hunter,
  logo-creator, nanobanana, producthunt, reddit, requesthunt
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# opc-skills — индекс бандла

Это **не один навык**, а пакет из 12 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй opc-skills.
[Задача; нужен вложенный навык: add-new-opc-skill]
```

## Пример

### Вход
```
Используй opc-skills.
Нужно: add-new-opc-skill.
```

### Выход
Открыт один вложенный SKILL.md из таблицы ниже; работа идёт по нему.

## Точки входа пакета

- `README.md` — точка входа пакета (README.md)

## Вложенные навыки

| Навык | Путь | Что делает |
|-------|------|------------|
| `add-new-opc-skill` | `.factory/skills/add-new-opc-skill/SKILL.md` | Checklist and automation guide for adding a new skill to the OPC Skills project. Ensures all required files, m |
| `archive` | `skills/archive/SKILL.md` | Archive session learnings, debugging solutions, and deployment logs to .archive/yyyy-mm-dd/ as indexed markdow |
| `banner-creator` | `skills/banner-creator/SKILL.md` | Create banners using AI image generation. Discuss format/style, generate variations, iterate with user feedbac |
| `domain-hunter` | `skills/domain-hunter/SKILL.md` | Search domains, compare prices, find promo codes, get purchase recommendations. Use when user wants to buy a d |
| `logo-creator` | `skills/logo-creator/SKILL.md` | Create logos using AI image generation. Discuss style/ratio, generate variations, iterate with user feedback,  |
| `nanobanana` | `skills/nanobanana/SKILL.md` | Generate and edit images using Google Gemini 3 Pro Image (Nano Banana Pro). Supports text-to-image, image edit |
| `producthunt` | `skills/producthunt/SKILL.md` | Search and retrieve content from Product Hunt. Get posts, topics, users, and collections via the GraphQL API.  |
| `reddit` | `skills/reddit/SKILL.md` | Search and retrieve content from Reddit. Get posts, comments, subreddit info, and user profiles via the public |
| `requesthunt` | `skills/requesthunt/SKILL.md` | Generate user demand research reports from real user feedback. Scrape and analyze feature requests, complaints |
| `seo-geo` | `skills/seo-geo/SKILL.md` | SEO & GEO (Generative Engine Optimization) for websites. Analyze keywords, generate schema markup, optimize fo |
| `twitter` | `skills/twitter/SKILL.md` | Search and retrieve content from Twitter/X. Get user info, tweets, replies, followers, communities, spaces, an |
| `template` | `template/SKILL.md` | Clear description of what this skill does and when to use it. Include trigger keywords and contexts inline, e. |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `.factory/skills/add-new-opc-skill/SKILL.md` | Вложенный навык |
| `skills/archive/SKILL.md` | Вложенный навык |
| `skills/banner-creator/SKILL.md` | Вложенный навык |
| `skills/domain-hunter/SKILL.md` | Вложенный навык |
| `skills/logo-creator/SKILL.md` | Вложенный навык |
| `skills/nanobanana/SKILL.md` | Вложенный навык |
| `skills/producthunt/SKILL.md` | Вложенный навык |
| `skills/reddit/SKILL.md` | Вложенный навык |
| `skills/requesthunt/SKILL.md` | Вложенный навык |
| `skills/seo-geo/SKILL.md` | Вложенный навык |
| `skills/twitter/SKILL.md` | Вложенный навык |
| `template/SKILL.md` | Вложенный навык |
