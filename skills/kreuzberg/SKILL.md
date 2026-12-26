---
name: kreuzberg
description: >
  Bundle index: 6 nested skills (api-server-mcp, chunking-embeddings,
  extraction-pipeline-patterns, format-specific-extraction,
  plugin-architecture-patterns, kreuzberg). Use when the user needs one of
  these skills or mentions kreuzberg: open exactly one nested SKILL.md from
  the table below.
version: 1.0.0
tags: [bundle, kreuzberg]
trigger: >
  kreuzberg, api-server-mcp, chunking-embeddings,
  extraction-pipeline-patterns, format-specific-extraction,
  plugin-architecture-patterns
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# kreuzberg — индекс бандла

Это **не один навык**, а пакет из 6 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй kreuzberg.
[Задача; нужен вложенный навык: api-server-mcp]
```

## Пример

### Вход
```
Используй kreuzberg.
Нужно: api-server-mcp.
```

### Выход
Открыт один вложенный SKILL.md из таблицы ниже; работа идёт по нему.

## Точки входа пакета

- `README.md` — точка входа пакета (README.md)

## Вложенные навыки

| Навык | Путь | Что делает |
|-------|------|------------|
| `api-server-mcp` | `.ai-rulez/skills/api-server-mcp/SKILL.md` | REST API server and MCP protocol integration. Use when the user asks for api server mcp or mentions api, serve |
| `chunking-embeddings` | `.ai-rulez/skills/chunking-embeddings/SKILL.md` | Chunking, embeddings, and RAG pipeline integration. Use when the user asks for chunking embeddings or mentions |
| `extraction-pipeline-patterns` | `.ai-rulez/skills/extraction-pipeline-patterns/SKILL.md` | Document extraction pipeline architecture and patterns. Use when the user asks for extraction pipeline pattern |
| `format-specific-extraction` | `.ai-rulez/skills/format-specific-extraction/SKILL.md` | Format-specific document extraction workflows. Use when the user asks for format specific extraction or mentio |
| `plugin-architecture-patterns` | `.ai-rulez/skills/plugin-architecture-patterns/SKILL.md` | Plugin architecture, registration, and trait patterns. Use when the user asks for plugin architecture patterns |
| `kreuzberg` | `skills/kreuzberg/SKILL.md` | Extract text, tables, metadata, and images from 91+ document formats (PDF, Office, images, HTML, email, archiv |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `.ai-rulez/skills/api-server-mcp/SKILL.md` | Вложенный навык |
| `.ai-rulez/skills/chunking-embeddings/SKILL.md` | Вложенный навык |
| `.ai-rulez/skills/extraction-pipeline-patterns/SKILL.md` | Вложенный навык |
| `.ai-rulez/skills/format-specific-extraction/SKILL.md` | Вложенный навык |
| `.ai-rulez/skills/plugin-architecture-patterns/SKILL.md` | Вложенный навык |
| `skills/kreuzberg/SKILL.md` | Вложенный навык |
