---
name: hand-drawn-diagrams
description: Create hand-drawn Excalidraw diagrams, flows, explainers, wireframes, and page mockups. Default to monochrome sketch output; allow restrained color only for page mockups when the user explicitly wants webpage-like fidelity.
version: 1.0.0
tags: [hand, drawn, diagrams, ai-skill]
trigger: hand-drawn-diagrams, hand, drawn, diagrams
tools: []
---

Follow the instructions in `./workflow.md`.

Key references:
- `references/index.md`
- `references/activation-routing.xml`
- `references/fundamental-shapes.md`

## Recommended: Chrome DevTools MCP

Install `chrome-devtools-mcp` for fast PNG and animated SVG rendering — uses a real browser, no Playwright install required.

```
npm install -g chrome-devtools-mcp
```

Then add it to your Claude Code MCP config (`~/.claude/settings.json`):

```json
{
  "mcpServers": {
    "chrome-devtools-mcp": {
      "command": "npx",
      "args": ["chrome-devtools-mcp"]
    }
  }
}
```

Without it, PNG and video rendering falls back to Playwright (slower, requires browser install).

## Как использовать

```
Используй hand-drawn-diagrams.
Create hand-drawn Excalidraw diagrams, flows, explainers, wireframes, and page mockups.
```

## Пример

### Вход
```
{
  "mcpServers": {
    "chrome-devtools-mcp": {
      "command": "npx",
      "args": ["chrome-devtools-mcp"]
    }
  }
}
```

### Выход
Результат по назначению навыка (Create hand-drawn Excalidraw diagrams, flows, explainers, wireframes, and page mockups). Ключевые разделы тела: Recommended: Chrome DevTools MCP.

## Ограничения

- Работай только внутри назначения навыка: Create hand-drawn Excalidraw diagrams, flows, explainers, wireframes, and page mockups. Задачи вне области — назови и подбери профильный навык через `scripts/route.py`.
- Не выдумывай факты, API и результаты проверок; непроверенное помечай «не проверено».
- Перед завершением сверь результат с запросом и покажи доказательства проверки.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Основная инструкция (этот файл) |
| `scripts/` | Скрипты автоматизации |
| `references/` | Справочные материалы (по требованию) |
| `assets/` | Ресурсы и шаблоны |
| `README.md` | Описание пакета |
