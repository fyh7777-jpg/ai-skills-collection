---
name: openaccountants
description: >
  Bundle of 2 nested skills. classifying-tax-transactions: Content skill for
  classifying business bank transactions into US federal Schedule C (Form
  1040) line items for sole proprietors and single-member LLCs
  tax-workflow-base: Workflow-only base skill for regulated-domain
  classification. Defines the three-state contract (clean /
  conservative-default-with-flag / refuse), the Use when user needs
  openaccountants: open exactly one nested SKILL.md below.
version: 1.0.0
tags: [bundle, openaccountants]
trigger: openaccountants, classifying-tax-transactions, tax-workflow-base
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# openaccountants — индекс бандла

Это **не один навык**, а пакет из 2 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй openaccountants.
[Задача; нужен вложенный навык: classifying-tax-transactions]
```

## Пример

### Вход
```
Используй openaccountants.
Нужно: classifying-tax-transactions.
```

### Выход
Открыт один вложенный SKILL.md из таблицы ниже; работа идёт по нему.

## Точки входа пакета

- `README.md` — точка входа пакета (README.md)

## Вложенные навыки

| Навык | Путь | Что делает |
|-------|------|------------|
| `classifying-tax-transactions` | `cookbook-contribution/custom_skills/classifying-tax-transactions/SKILL.md` | Content skill for classifying business bank transactions into US federal Schedule C (Form 1040) line items for |
| `tax-workflow-base` | `cookbook-contribution/custom_skills/tax-workflow-base/SKILL.md` | Workflow-only base skill for regulated-domain classification. Defines the three-state contract (clean / conser |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `cookbook-contribution/custom_skills/classifying-tax-transactions/SKILL.md` | Вложенный навык |
| `cookbook-contribution/custom_skills/tax-workflow-base/SKILL.md` | Вложенный навык |
