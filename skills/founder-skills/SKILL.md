---
name: founder-skills
description: >
  Bundle index: 15 nested skills (brand-copywriter, competitor-intel,
  cro-optimization, go-to-market-plan, lead-magnet-generator,
  linkedin-writer…). Use when the user needs one of these skills or mentions
  founder skills: open exactly one nested SKILL.md from the table below.
version: 1.0.0
tags: [bundle, founder, skills]
trigger: >
  founder-skills, brand-copywriter, competitor-intel, cro-optimization,
  go-to-market-plan, lead-magnet-generator, linkedin-writer, marketing-ideas,
  outreach-specialist, prd-generator
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# founder-skills — индекс бандла

Это **не один навык**, а пакет из 15 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй founder-skills.
[Задача; нужен вложенный навык: brand-copywriter]
```

## Пример

### Вход
```
Используй founder-skills.
Нужно: brand-copywriter.
```

### Выход
Открыт один вложенный SKILL.md из таблицы ниже; работа идёт по нему.

## Точки входа пакета

- `README.md` — точка входа пакета (README.md)
- `CLAUDE.md` — точка входа пакета (CLAUDE.md)

## Вложенные навыки

| Навык | Путь | Что делает |
|-------|------|------------|
| `brand-copywriter` | `skills/brand-copywriter/SKILL.md` | Writes marketing copy using proven copywriting frameworks. Use when user needs copy for ads (Facebook, Instagr |
| `competitor-intel` | `skills/competitor-intel/SKILL.md` | Analyzes competitors using web research to provide verified business metrics, actionable leverage strategies,  |
| `cro-optimization` | `skills/cro-optimization/SKILL.md` | Analyzes landing pages and provides detailed CRO (Conversion Rate Optimization) recommendations. Use when user |
| `go-to-market-plan` | `skills/go-to-market-plan/SKILL.md` | Analyzes the founder's business context to deliver 3 best go-to-market strategies tailored to their current st |
| `lead-magnet-generator` | `skills/lead-magnet-generator/SKILL.md` | Creates viral lead magnet posts that drive comments and DMs. Produces 2 versions - a quick punchy format and a |
| `linkedin-writer` | `skills/linkedin-writer/SKILL.md` | Creates viral LinkedIn posts using proven formats, post templates, and voice matching. Use when user needs eng |
| `marketing-ideas` | `skills/marketing-ideas/SKILL.md` | Produces the best marketing ideas for your business by analyzing your FOUNDER_CONTEXT and matching it against  |
| `outreach-specialist` | `skills/outreach-specialist/SKILL.md` | Crafts high-converting outreach messages and email sequences for cold outreach, LinkedIn DMs, and follow-ups.  |
| `prd-generator` | `skills/prd-generator/SKILL.md` | Generates professional PRD (Product Requirements Document) files optimized for AI coding tools. Takes a rough  |
| `pricing-strategist` | `skills/pricing-strategist/SKILL.md` | Builds comprehensive pricing strategies by reading business context and asking targeted questions interactivel |
| `product-hunt-launch-plan` | `skills/product-hunt-launch-plan/SKILL.md` | Creates a comprehensive, personalized Product Hunt launch plan to rank #1. Use when user needs a step-by-step  |
| `sop-creator` | `skills/sop-creator/SKILL.md` | Creates detailed Standard Operating Procedures (SOPs) for business processes. Use when user needs SOPs, proces |
| `strategic-planning` | `skills/strategic-planning/SKILL.md` | Analyzes the founder's business context to deliver the 3 highest-impact next moves for growth (marketing or sa |
| `viral-hook-creator` | `skills/viral-hook-creator/SKILL.md` | Creates viral social media hooks using proven psychological patterns and trigger words. Use when user needs at |
| `x-writer` | `skills/x-writer/SKILL.md` | Creates viral X (Twitter) posts using proven formats, post templates, and creator voice matching. Use when use |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `skills/brand-copywriter/SKILL.md` | Вложенный навык |
| `skills/competitor-intel/SKILL.md` | Вложенный навык |
| `skills/cro-optimization/SKILL.md` | Вложенный навык |
| `skills/go-to-market-plan/SKILL.md` | Вложенный навык |
| `skills/lead-magnet-generator/SKILL.md` | Вложенный навык |
| `skills/linkedin-writer/SKILL.md` | Вложенный навык |
| `skills/marketing-ideas/SKILL.md` | Вложенный навык |
| `skills/outreach-specialist/SKILL.md` | Вложенный навык |
| `skills/prd-generator/SKILL.md` | Вложенный навык |
| `skills/pricing-strategist/SKILL.md` | Вложенный навык |
| `skills/product-hunt-launch-plan/SKILL.md` | Вложенный навык |
| `skills/sop-creator/SKILL.md` | Вложенный навык |
| `skills/strategic-planning/SKILL.md` | Вложенный навык |
| `skills/viral-hook-creator/SKILL.md` | Вложенный навык |
| `skills/x-writer/SKILL.md` | Вложенный навык |
