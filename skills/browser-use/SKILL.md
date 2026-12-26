---
name: browser-use
description: >
  Bundle index: 4 nested skills (browser-use, cloud, open-source,
  remote-browser). Use when the user needs one of these skills or mentions
  browser use: open exactly one nested SKILL.md from the table below.
version: 1.0.0
tags: [bundle, browser, use]
trigger: browser-use, cloud, open-source, remote-browser
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# browser-use — индекс бандла

Это **не один навык**, а пакет из 4 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй browser-use.
[Задача; нужен вложенный навык: browser-use]
```

## Пример

### Вход
```
Используй browser-use.
Нужно: browser-use.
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
| `browser-use` | `skills/browser-use/SKILL.md` | Automates browser interactions for web testing, form filling, screenshots, and data extraction. Use when the u |
| `cloud` | `skills/cloud/SKILL.md` | Documentation reference for using Browser Use Cloud — the hosted API and SDK for browser automation. Use this  |
| `open-source` | `skills/open-source/SKILL.md` | Documentation reference for writing Python code using the browser-use open-source library. Use this skill when |
| `remote-browser` | `skills/remote-browser/SKILL.md` | Controls a local browser from a sandboxed remote machine. Use when the agent is running in a sandbox (no GUI)  |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `skills/browser-use/SKILL.md` | Вложенный навык |
| `skills/cloud/SKILL.md` | Вложенный навык |
| `skills/open-source/SKILL.md` | Вложенный навык |
| `skills/remote-browser/SKILL.md` | Вложенный навык |
