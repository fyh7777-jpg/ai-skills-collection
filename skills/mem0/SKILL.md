---
name: mem0
description: >
  Bundle index: 9 nested skills (mem0-mcp, mem0, memory-dream, memory-triage,
  mem0-cli, mem0-integrate…). Use when the user needs one of these skills or
  mentions mem0: open exactly one nested SKILL.md from the table below.
version: 1.0.0
tags: [bundle, mem0]
trigger: >
  mem0, mem0-mcp, memory-dream, memory-triage, mem0-cli, mem0-integrate,
  mem0-test-integration, mem0-vercel-ai-sdk
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# mem0 — индекс бандла

Это **не один навык**, а пакет из 9 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй mem0.
[Задача; нужен вложенный навык: mem0-mcp]
```

## Пример

### Вход
```
Используй mem0.
Нужно: mem0-mcp.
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
| `mem0-mcp` | `mem0-plugin/skills/mem0-mcp/SKILL.md` | Mem0 memory protocol for agents using the mem0 MCP tools (Claude Code, Cursor, Codex, and any other MCP-aware  |
| `mem0` | `mem0-plugin/skills/mem0/SKILL.md` | Mem0 Platform SDK for adding persistent memory to AI applications. TRIGGER when: user mentions "mem0", "Memory |
| `memory-dream` | `openclaw/skills/memory-dream/SKILL.md` | Memory consolidation protocol. Reviews all stored memories, merges duplicates, removes noise and credentials,  |
| `memory-triage` | `openclaw/skills/memory-triage/SKILL.md` | Persistent long-term memory protocol powered by mem0. Evaluate conversations for durable facts worth storing v |
| `mem0-cli` | `skills/mem0-cli/SKILL.md` | Mem0 CLI -- the command-line interface for mem0 memory operations. TRIGGER when: user mentions "mem0 cli", "me |
| `mem0-integrate` | `skills/mem0-integrate/SKILL.md` | Integrate Mem0 into an existing repository using a goal-driven, TDD pipeline. Detects the repo's language auto |
| `mem0-test-integration` | `skills/mem0-test-integration/SKILL.md` | Verify a Mem0 integration produced by /mem0-integrate. Runs in the same workspace on the same branch (loose co |
| `mem0-vercel-ai-sdk` | `skills/mem0-vercel-ai-sdk/SKILL.md` | Mem0 provider for Vercel AI SDK (@mem0/vercel-ai-provider). TRIGGER when: user mentions "vercel ai sdk", "@mem |
| `mem0` | `skills/mem0/SKILL.md` | Mem0 Platform SDK for adding persistent memory to AI applications. TRIGGER when: user mentions "mem0", "Memory |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `mem0-plugin/skills/mem0-mcp/SKILL.md` | Вложенный навык |
| `mem0-plugin/skills/mem0/SKILL.md` | Вложенный навык |
| `openclaw/skills/memory-dream/SKILL.md` | Вложенный навык |
| `openclaw/skills/memory-triage/SKILL.md` | Вложенный навык |
| `skills/mem0-cli/SKILL.md` | Вложенный навык |
| `skills/mem0-integrate/SKILL.md` | Вложенный навык |
| `skills/mem0-test-integration/SKILL.md` | Вложенный навык |
| `skills/mem0-vercel-ai-sdk/SKILL.md` | Вложенный навык |
| `skills/mem0/SKILL.md` | Вложенный навык |
