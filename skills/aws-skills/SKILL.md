---
name: aws-skills
description: >
  Bundle index: 5 nested skills (aws-agentic-ai, aws-cdk-development,
  aws-mcp-setup, aws-cost-operations, aws-serverless-eda). Use when the user
  needs one of these skills or mentions aws skills: open exactly one nested
  SKILL.md from the table below.
version: 1.0.0
tags: [bundle, aws, skills]
trigger: >
  aws-skills, aws-agentic-ai, aws-cdk-development, aws-mcp-setup,
  aws-cost-operations, aws-serverless-eda
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# aws-skills — индекс бандла

Это **не один навык**, а пакет из 5 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй aws-skills.
[Задача; нужен вложенный навык: aws-agentic-ai]
```

## Пример

### Вход
```
Используй aws-skills.
Нужно: aws-agentic-ai.
```

### Выход
Открыт один вложенный SKILL.md из таблицы ниже; работа идёт по нему.

## Точки входа пакета

- `README.md` — точка входа пакета (README.md)
- `CLAUDE.md` — точка входа пакета (CLAUDE.md)

## Вложенные навыки

| Навык | Путь | Что делает |
|-------|------|------------|
| `aws-agentic-ai` | `plugins/aws-agentic-ai/skills/aws-agentic-ai/SKILL.md` | AWS Bedrock AgentCore comprehensive expert for deploying and managing AI agents at scale. Use when working wit |
| `aws-cdk-development` | `plugins/aws-cdk/skills/aws-cdk-development/SKILL.md` | AWS Cloud Development Kit (CDK) expert for building cloud infrastructure with TypeScript/Python. Use when crea |
| `aws-mcp-setup` | `plugins/aws-common/skills/aws-mcp-setup/SKILL.md` | Configure AWS MCP servers for documentation search and API access. Use when setting up AWS MCP, configuring AW |
| `aws-cost-operations` | `plugins/aws-cost-ops/skills/aws-cost-operations/SKILL.md` | AWS cost optimization, monitoring, and operational excellence expert. Use when analyzing AWS bills, estimating |
| `aws-serverless-eda` | `plugins/serverless-eda/skills/aws-serverless-eda/SKILL.md` | AWS serverless and event-driven architecture expert based on Well-Architected Framework. Use when building ser |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `plugins/aws-agentic-ai/skills/aws-agentic-ai/SKILL.md` | Вложенный навык |
| `plugins/aws-cdk/skills/aws-cdk-development/SKILL.md` | Вложенный навык |
| `plugins/aws-common/skills/aws-mcp-setup/SKILL.md` | Вложенный навык |
| `plugins/aws-cost-ops/skills/aws-cost-operations/SKILL.md` | Вложенный навык |
| `plugins/serverless-eda/skills/aws-serverless-eda/SKILL.md` | Вложенный навык |
