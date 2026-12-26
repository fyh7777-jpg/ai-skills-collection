---
name: claude-seo
description: >
  Bundle index: 28 nested skills (seo-image-gen, seo-dataforseo,
  seo-firecrawl, seo-audit, seo-backlinks, seo-cluster…). Use when the user
  needs one of these skills or mentions claude seo: open exactly one nested
  SKILL.md from the table below.
version: 1.0.0
tags: [bundle, claude, seo]
trigger: >
  claude-seo, seo-image-gen, seo-dataforseo, seo-firecrawl, seo-audit,
  seo-backlinks, seo-cluster, seo-competitor-pages, seo-content-brief,
  seo-content
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# claude-seo — индекс бандла

Это **не один навык**, а пакет из 28 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй claude-seo.
[Задача; нужен вложенный навык: seo-image-gen]
```

## Пример

### Вход
```
Используй claude-seo.
Нужно: seo-image-gen.
```

### Выход
Открыт один вложенный SKILL.md из таблицы ниже; работа идёт по нему.

## Точки входа пакета

- `README.md` — точка входа пакета (README.md)
- `AGENTS.md` — точка входа пакета (AGENTS.md)
- `CLAUDE.md` — точка входа пакета (CLAUDE.md)

## Вложенные навыки

| Навык | Путь | Что делает |
|-------|------|------------|
| `seo-image-gen` | `extensions/banana/skills/seo-image-gen/SKILL.md` | AI image generation for SEO assets: OG/social preview images, blog hero images, schema images, product photogr |
| `seo-dataforseo` | `extensions/dataforseo/skills/seo-dataforseo/SKILL.md` | Live SEO data via DataForSEO MCP server. SERP analysis (Google, Bing, Yahoo, YouTube, Google Images), keyword  |
| `seo-firecrawl` | `extensions/firecrawl/skills/seo-firecrawl/SKILL.md` | Full-site crawling, scraping, and site mapping via Firecrawl MCP. Use when user says "crawl site", "map site", |
| `seo-audit` | `skills/seo-audit/SKILL.md` | Full website SEO audit with parallel subagent delegation. Crawls up to 500 pages, detects business type, deleg |
| `seo-backlinks` | `skills/seo-backlinks/SKILL.md` | Backlink profile analysis: referring domains, anchor text distribution, toxic link detection, competitor gap a |
| `seo-cluster` | `skills/seo-cluster/SKILL.md` | SERP-based semantic topic clustering for content architecture planning. Groups keywords by actual Google SERP  |
| `seo-competitor-pages` | `skills/seo-competitor-pages/SKILL.md` | Generate SEO-optimized competitor comparison and alternatives pages. Covers "X vs Y" layouts, "alternatives to |
| `seo-content-brief` | `skills/seo-content-brief/SKILL.md` | Generate competitive SEO content briefs with per-section word counts, competitor scoring, keyword density guid |
| `seo-content` | `skills/seo-content/SKILL.md` | Content quality and E-E-A-T analysis with AI citation readiness assessment. Use when user says "content qualit |
| `seo-dataforseo` | `skills/seo-dataforseo/SKILL.md` | Live SEO data via DataForSEO MCP server. SERP analysis (Google, Bing, Yahoo, YouTube, Google Images), keyword  |
| `seo-drift` | `skills/seo-drift/SKILL.md` | SEO drift monitoring: capture baselines of SEO-critical elements, detect changes, and track regressions over t |
| `seo-ecommerce` | `skills/seo-ecommerce/SKILL.md` | E-commerce SEO analysis: Google Shopping visibility, Amazon marketplace intelligence, product schema validatio |
| `seo-flow` | `skills/seo-flow/SKILL.md` | FLOW framework integration — evidence-led SEO using the Find → Leverage → Optimize → Win loop. Surfaces stage- |
| `seo-geo` | `skills/seo-geo/SKILL.md` | Optimize content for AI Overviews (formerly SGE), ChatGPT web search, Perplexity, and other AI-powered search  |
| `seo-google` | `skills/seo-google/SKILL.md` | Google SEO APIs: Search Console (Search Analytics, URL Inspection, Sitemaps), PageSpeed Insights v5, CrUX fiel |
| `seo-hreflang` | `skills/seo-hreflang/SKILL.md` | Hreflang and international SEO audit, validation, and generation. Detects common mistakes, validates language/ |
| `seo-image-gen` | `skills/seo-image-gen/SKILL.md` | AI image generation for SEO assets: OG/social preview images, blog hero images, schema images, product photogr |
| `seo-images` | `skills/seo-images/SKILL.md` | Image optimization analysis for SEO and performance. Checks alt text, file sizes, formats, responsive images,  |
| `seo-local` | `skills/seo-local/SKILL.md` | Local SEO analysis covering Google Business Profile optimization, NAP consistency, citation health, review sig |
| `seo-maps` | `skills/seo-maps/SKILL.md` | Maps intelligence for local SEO — geo-grid rank tracking, GBP profile auditing via API, review intelligence ac |
| `seo-page` | `skills/seo-page/SKILL.md` | Deep single-page SEO analysis covering on-page elements, content quality, technical meta tags, schema, images, |
| `seo-plan` | `skills/seo-plan/SKILL.md` | Strategic SEO planning for new or existing websites. Industry-specific templates, competitive analysis, conten |
| `seo-programmatic` | `skills/seo-programmatic/SKILL.md` | Programmatic SEO planning and analysis for pages generated at scale from data sources. Covers template engines |
| `seo-schema` | `skills/seo-schema/SKILL.md` | Detect, validate, and generate Schema.org structured data. JSON-LD format preferred. Use when user says "schem |
| `seo-sitemap` | `skills/seo-sitemap/SKILL.md` | Analyze existing XML sitemaps or generate new ones with industry templates. Validates format, URLs, and struct |
| `seo-sxo` | `skills/seo-sxo/SKILL.md` | Search Experience Optimization: reads Google SERPs backwards to detect page-type mismatches, derives user stor |
| `seo-technical` | `skills/seo-technical/SKILL.md` | Technical SEO audit across 9 categories: crawlability, indexability, security, URL structure, mobile, Core Web |
| `seo` | `skills/seo/SKILL.md` | Comprehensive SEO analysis for any website or business type. Full site audits, single-page analysis, technical |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `extensions/banana/skills/seo-image-gen/SKILL.md` | Вложенный навык |
| `extensions/dataforseo/skills/seo-dataforseo/SKILL.md` | Вложенный навык |
| `extensions/firecrawl/skills/seo-firecrawl/SKILL.md` | Вложенный навык |
| `skills/seo-audit/SKILL.md` | Вложенный навык |
| `skills/seo-backlinks/SKILL.md` | Вложенный навык |
| `skills/seo-cluster/SKILL.md` | Вложенный навык |
| `skills/seo-competitor-pages/SKILL.md` | Вложенный навык |
| `skills/seo-content-brief/SKILL.md` | Вложенный навык |
| `skills/seo-content/SKILL.md` | Вложенный навык |
| `skills/seo-dataforseo/SKILL.md` | Вложенный навык |
| `skills/seo-drift/SKILL.md` | Вложенный навык |
| `skills/seo-ecommerce/SKILL.md` | Вложенный навык |
| `skills/seo-flow/SKILL.md` | Вложенный навык |
| `skills/seo-geo/SKILL.md` | Вложенный навык |
| `skills/seo-google/SKILL.md` | Вложенный навык |
| `skills/seo-hreflang/SKILL.md` | Вложенный навык |
| `skills/seo-image-gen/SKILL.md` | Вложенный навык |
| `skills/seo-images/SKILL.md` | Вложенный навык |
| `skills/seo-local/SKILL.md` | Вложенный навык |
| `skills/seo-maps/SKILL.md` | Вложенный навык |
| `skills/seo-page/SKILL.md` | Вложенный навык |
| `skills/seo-plan/SKILL.md` | Вложенный навык |
| `skills/seo-programmatic/SKILL.md` | Вложенный навык |
| `skills/seo-schema/SKILL.md` | Вложенный навык |
| `skills/seo-sitemap/SKILL.md` | Вложенный навык |
| `skills/seo-sxo/SKILL.md` | Вложенный навык |
| `skills/seo-technical/SKILL.md` | Вложенный навык |
| `skills/seo/SKILL.md` | Вложенный навык |
