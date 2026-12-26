---
name: qdrant-skills
description: >
  Bundle index: 26 nested skills (qdrant-clients-sdk,
  qdrant-deployment-options, qdrant-model-migration, qdrant-monitoring,
  debugging, setup…). Use when the user needs one of these skills or mentions
  qdrant skills: open exactly one nested SKILL.md from the table below.
version: 1.0.0
tags: [bundle, qdrant, skills]
trigger: >
  qdrant-skills, qdrant-clients-sdk, qdrant-deployment-options,
  qdrant-model-migration, qdrant-monitoring, debugging, setup,
  qdrant-performance-optimization, indexing-performance-optimization,
  memory-usage-optimization
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# qdrant-skills — индекс бандла

Это **не один навык**, а пакет из 26 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй qdrant-skills.
[Задача; нужен вложенный навык: qdrant-clients-sdk]
```

## Пример

### Вход
```
Используй qdrant-skills.
Нужно: qdrant-clients-sdk.
```

### Выход
Открыт один вложенный SKILL.md из таблицы ниже; работа идёт по нему.

## Точки входа пакета

- `README.md` — точка входа пакета (README.md)
- `AGENTS.md` — точка входа пакета (AGENTS.md)

## Вложенные навыки

| Навык | Путь | Что делает |
|-------|------|------------|
| `qdrant-clients-sdk` | `skills/qdrant-clients-sdk/SKILL.md` | Qdrant provides client SDKs for various programming languages, allowing easy integration with Qdrant deploymen |
| `qdrant-deployment-options` | `skills/qdrant-deployment-options/SKILL.md` | Guides Qdrant deployment selection. Use when someone asks 'how to deploy Qdrant', 'Docker vs Cloud', 'local mo |
| `qdrant-model-migration` | `skills/qdrant-model-migration/SKILL.md` | Guides embedding model migration in Qdrant without downtime. Use when someone asks 'how to switch embedding mo |
| `qdrant-monitoring` | `skills/qdrant-monitoring/SKILL.md` | Guides Qdrant monitoring and observability setup. Use when someone asks 'how to monitor Qdrant', 'what metrics |
| `debugging` | `skills/qdrant-monitoring/debugging/SKILL.md` | Diagnoses Qdrant production issues using metrics and observability tools. Use when someone reports 'optimizer  |
| `setup` | `skills/qdrant-monitoring/setup/SKILL.md` | Guides Qdrant monitoring setup including Prometheus scraping, health probes, Hybrid Cloud metrics, alerting, a |
| `qdrant-performance-optimization` | `skills/qdrant-performance-optimization/SKILL.md` | Different techniques to optimize the performance of Qdrant, including indexing strategies, query optimization, |
| `indexing-performance-optimization` | `skills/qdrant-performance-optimization/indexing-performance-optimization/SKILL.md` | Diagnoses and fixes slow Qdrant indexing and data ingestion. Use when someone reports 'uploads are slow', 'ind |
| `memory-usage-optimization` | `skills/qdrant-performance-optimization/memory-usage-optimization/SKILL.md` | Diagnoses and reduces Qdrant memory usage. Use when someone reports 'memory too high', 'RAM keeps growing', 'n |
| `search-speed-optimization` | `skills/qdrant-performance-optimization/search-speed-optimization/SKILL.md` | Diagnoses and fixes slow Qdrant search. Use when someone reports 'search is slow', 'high latency', 'queries ta |
| `qdrant-scaling` | `skills/qdrant-scaling/SKILL.md` | Guides Qdrant scaling decisions. Use when someone asks 'how many nodes do I need', 'data doesn't fit on one no |
| `minimize-latency` | `skills/qdrant-scaling/minimize-latency/SKILL.md` | Guides Qdrant query latency optimization. Use when someone asks 'search is slow', 'how to reduce latency', 'p9 |
| `scaling-data-volume` | `skills/qdrant-scaling/scaling-data-volume/SKILL.md` | Guides Qdrant data volume scaling decisions. Use when someone asks 'data doesn't fit on one node', 'too much d |
| `horizontal-scaling` | `skills/qdrant-scaling/scaling-data-volume/horizontal-scaling/SKILL.md` | Diagnoses and guides Qdrant horizontal scaling decisions. Use when someone asks 'vertical or horizontal?', 'ho |
| `sliding-time-window` | `skills/qdrant-scaling/scaling-data-volume/sliding-time-window/SKILL.md` | Guides sliding time window scaling in Qdrant. Use when someone asks 'only recent data matters', 'how to expire |
| `tenant-scaling` | `skills/qdrant-scaling/scaling-data-volume/tenant-scaling/SKILL.md` | Guides Qdrant multi-tenant scaling. Use when someone asks 'how to scale tenants', 'one collection per tenant?' |
| `vertical-scaling` | `skills/qdrant-scaling/scaling-data-volume/vertical-scaling/SKILL.md` | Guides Qdrant vertical scaling decisions. Use when someone asks 'how to scale up a node', 'need more RAM', 'up |
| `scaling-qps` | `skills/qdrant-scaling/scaling-qps/SKILL.md` | Guides Qdrant query throughput (QPS) scaling. Use when someone asks 'how to increase QPS', 'need more throughp |
| `scaling-query-volume` | `skills/qdrant-scaling/scaling-query-volume/SKILL.md` | Guides Qdrant query volume scaling. Use when someone asks 'query returns too many results', 'scroll performanc |
| `qdrant-search-quality` | `skills/qdrant-search-quality/SKILL.md` | Diagnoses and improves Qdrant search relevance. Use when someone reports 'search results are bad', 'wrong resu |
| `diagnosis` | `skills/qdrant-search-quality/diagnosis/SKILL.md` | Diagnoses Qdrant search quality issues. Use when someone reports 'results are bad', 'wrong results', 'not rele |
| `search-strategies` | `skills/qdrant-search-quality/search-strategies/SKILL.md` | Guides Qdrant search strategy selection. Use when someone asks 'should I use hybrid search?', 'how to rerank?' |
| `hybrid-search` | `skills/qdrant-search-quality/search-strategies/hybrid-search/SKILL.md` | Explains hybrid search in Qdrant. Use when someone asks 'how do I setup hybrid search?', 'how to combine keywo |
| `combining-searches` | `skills/qdrant-search-quality/search-strategies/hybrid-search/combining-searches/SKILL.md` | Use when someone asks 'RRF or DBSF?', 'how to combine sparse and dense', 'how to combine scores from multiple  |
| `search-types` | `skills/qdrant-search-quality/search-strategies/hybrid-search/search-types/SKILL.md` | Use when someone asks 'how to combine lexical and semantic retrieval', 'dense and sparse in one search?', 'how |
| `qdrant-version-upgrade` | `skills/qdrant-version-upgrade/SKILL.md` | Guidance on how to upgrade your Qdrant version without interrupting the availability of your application and e |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `skills/qdrant-clients-sdk/SKILL.md` | Вложенный навык |
| `skills/qdrant-deployment-options/SKILL.md` | Вложенный навык |
| `skills/qdrant-model-migration/SKILL.md` | Вложенный навык |
| `skills/qdrant-monitoring/SKILL.md` | Вложенный навык |
| `skills/qdrant-monitoring/debugging/SKILL.md` | Вложенный навык |
| `skills/qdrant-monitoring/setup/SKILL.md` | Вложенный навык |
| `skills/qdrant-performance-optimization/SKILL.md` | Вложенный навык |
| `skills/qdrant-performance-optimization/indexing-performance-optimization/SKILL.md` | Вложенный навык |
| `skills/qdrant-performance-optimization/memory-usage-optimization/SKILL.md` | Вложенный навык |
| `skills/qdrant-performance-optimization/search-speed-optimization/SKILL.md` | Вложенный навык |
| `skills/qdrant-scaling/SKILL.md` | Вложенный навык |
| `skills/qdrant-scaling/minimize-latency/SKILL.md` | Вложенный навык |
| `skills/qdrant-scaling/scaling-data-volume/SKILL.md` | Вложенный навык |
| `skills/qdrant-scaling/scaling-data-volume/horizontal-scaling/SKILL.md` | Вложенный навык |
| `skills/qdrant-scaling/scaling-data-volume/sliding-time-window/SKILL.md` | Вложенный навык |
| `skills/qdrant-scaling/scaling-data-volume/tenant-scaling/SKILL.md` | Вложенный навык |
| `skills/qdrant-scaling/scaling-data-volume/vertical-scaling/SKILL.md` | Вложенный навык |
| `skills/qdrant-scaling/scaling-qps/SKILL.md` | Вложенный навык |
| `skills/qdrant-scaling/scaling-query-volume/SKILL.md` | Вложенный навык |
| `skills/qdrant-search-quality/SKILL.md` | Вложенный навык |
| `skills/qdrant-search-quality/diagnosis/SKILL.md` | Вложенный навык |
| `skills/qdrant-search-quality/search-strategies/SKILL.md` | Вложенный навык |
| `skills/qdrant-search-quality/search-strategies/hybrid-search/SKILL.md` | Вложенный навык |
| `skills/qdrant-search-quality/search-strategies/hybrid-search/combining-searches/SKILL.md` | Вложенный навык |
| `skills/qdrant-search-quality/search-strategies/hybrid-search/search-types/SKILL.md` | Вложенный навык |
| `skills/qdrant-version-upgrade/SKILL.md` | Вложенный навык |
