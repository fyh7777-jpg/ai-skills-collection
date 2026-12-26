---
name: qdrant-performance-optimization
description: "Different techniques to optimize the performance of Qdrant, including indexing strategies, query optimization, and hardware considerations. Use when you want to improve the speed and efficiency of your Qdrant deployment."
allowed-tools:
  - Read
  - Grep
  - Glob
version: 1.0.0
tags: [qdrant, performance, optimization, ai-skill]
trigger: qdrant-performance-optimization, qdrant, performance, optimization
tools: []
---


# Qdrant Performance Optimization

There are different aspects of Qdrant performance, this document serves as a navigation hub for different aspects of performance optimization in Qdrant.


## Search Speed Optimization

There are two different criteria for search speed: latency and throughput. 
Latency is the time it takes to get a response for a single query, while throughput is the number of queries that can be processed in a given time frame.
Depending on your use case, you may want to optimize for one or both of these metrics.

More on search speed optimization can be found in the [Search Speed Optimization](search-speed-optimization/SKILL.md) skill.


## Indexing Performance Optimization

Qdrant needs to build a vector index to perform efficient similarity search. The time it takes to build the index can vary depending on the size of your dataset, hardware, and configuration.

More on indexing performance optimization can be found in the [Indexing Performance Optimization](indexing-performance-optimization/SKILL.md) skill.


## Memory Usage Optimization

Vector search can be memory intensive, especially when dealing with large datasets.
Qdrant has a flexible memory management system, which allows you to precisely control which parts of storage are kept in memory and which are stored on disk. This can help you optimize memory usage without sacrificing performance.

More on memory usage optimization can be found in the [Memory Usage Optimization](memory-usage-optimization/SKILL.md) skill.

## Как использовать

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
```
Используй qdrant-performance-optimization.
[Опиши задачу и входные данные здесь.]
```

## Пример

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
### Вход
```
Используй qdrant-performance-optimization.
Реши задачу в области «qdrant performance optimization» по запросу ниже.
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
