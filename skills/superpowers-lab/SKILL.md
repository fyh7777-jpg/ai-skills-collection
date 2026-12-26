---
name: superpowers-lab
description: >
  Bundle index: 5 nested skills (finding-duplicate-functions, mcp-cli,
  slack-messaging, using-tmux-for-interactive-commands, windows-vm). Use when
  the user needs one of these skills or mentions superpowers lab: open exactly
  one nested SKILL.md from the table below.
version: 1.0.0
tags: [bundle, superpowers, lab]
trigger: >
  superpowers-lab, finding-duplicate-functions, mcp-cli, slack-messaging,
  using-tmux-for-interactive-commands, windows-vm
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# superpowers-lab — индекс бандла

Это **не один навык**, а пакет из 5 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй superpowers-lab.
[Задача; нужен вложенный навык: finding-duplicate-functions]
```

## Пример

### Вход
```
Используй superpowers-lab.
Нужно: finding-duplicate-functions.
```

### Выход
Открыт один вложенный SKILL.md из таблицы ниже; работа идёт по нему.

## Точки входа пакета

- `README.md` — точка входа пакета (README.md)

## Вложенные навыки

| Навык | Путь | Что делает |
|-------|------|------------|
| `finding-duplicate-functions` | `skills/finding-duplicate-functions/SKILL.md` | Use when auditing a codebase for semantic duplication - functions that do the same thing but have different na |
| `mcp-cli` | `skills/mcp-cli/SKILL.md` | Use MCP servers on-demand via the mcp CLI tool - discover tools, resources, and prompts without polluting cont |
| `slack-messaging` | `skills/slack-messaging/SKILL.md` | Use when asked to send or read Slack messages, check Slack channels, test Slack integrations, or interact with |
| `using-tmux-for-interactive-commands` | `skills/using-tmux-for-interactive-commands/SKILL.md` | Use when you need to run interactive CLI tools (vim, git rebase -i, Python REPL, etc.) that require real-time  |
| `windows-vm` | `skills/windows-vm/SKILL.md` | Create, manage, or connect to a headless Windows 11 VM running in Docker with SSH access. Use when the user wa |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `skills/finding-duplicate-functions/SKILL.md` | Вложенный навык |
| `skills/mcp-cli/SKILL.md` | Вложенный навык |
| `skills/slack-messaging/SKILL.md` | Вложенный навык |
| `skills/using-tmux-for-interactive-commands/SKILL.md` | Вложенный навык |
| `skills/windows-vm/SKILL.md` | Вложенный навык |
