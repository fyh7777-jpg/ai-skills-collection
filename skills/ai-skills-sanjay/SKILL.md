---
name: ai-skills-sanjay
description: >
  Bundle index: 20 nested skills (atlassian, azure-devops, deep-research,
  elevenlabs, gmail, google-calendar…). Use when the user needs one of these
  skills or mentions ai skills sanjay: open exactly one nested SKILL.md from
  the table below.
version: 1.0.0
tags: [bundle, ai, skills]
trigger: >
  ai-skills-sanjay, atlassian, azure-devops, deep-research, elevenlabs, gmail,
  google-calendar, google-chat, google-docs, google-drive
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# ai-skills-sanjay — индекс бандла

Это **не один навык**, а пакет из 20 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй ai-skills-sanjay.
[Задача; нужен вложенный навык: atlassian]
```

## Пример

### Вход
```
Используй ai-skills-sanjay.
Нужно: atlassian.
```

### Выход
Открыт один вложенный SKILL.md из таблицы ниже; работа идёт по нему.

## Точки входа пакета

- `README.md` — точка входа пакета (README.md)

## Вложенные навыки

| Навык | Путь | Что делает |
|-------|------|------------|
| `atlassian` | `skills/atlassian/SKILL.md` | Manage Jira issues and Confluence wiki pages in Atlassian Cloud. Use when: (1) searching/creating/updating Jir |
| `azure-devops` | `skills/azure-devops/SKILL.md` | Manage Azure DevOps projects, work items, repos, PRs, pipelines, wikis, test plans, security alerts, variable  |
| `deep-research` | `skills/deep-research/SKILL.md` | Execute autonomous multi-step research using Google Gemini Deep Research Agent. Use for: market analysis, comp |
| `elevenlabs` | `skills/elevenlabs/SKILL.md` | Convert documents and text to audio using ElevenLabs text-to-speech. Use this skill when the user wants to cre |
| `gmail` | `skills/gmail/SKILL.md` | Interact with Gmail - search emails, read messages, send emails, create drafts, and manage labels. Use when us |
| `google-calendar` | `skills/google-calendar/SKILL.md` | Interact with Google Calendar - list calendars, view events, create/update/delete events, and find free time.  |
| `google-chat` | `skills/google-chat/SKILL.md` | Interact with Google Chat - list spaces, send messages, read conversations, and manage DMs. Use when user asks |
| `google-docs` | `skills/google-docs/SKILL.md` | Interact with Google Docs - create documents, search by title, read content, and edit text. Use when user asks |
| `google-drive` | `skills/google-drive/SKILL.md` | Interact with Google Drive - search files, find folders, list contents, download files, upload files, create f |
| `google-sheets` | `skills/google-sheets/SKILL.md` | Read and write Google Sheets spreadsheets - get content, update cells, append rows, fetch specific ranges, sea |
| `google-slides` | `skills/google-slides/SKILL.md` | Read and write Google Slides presentations - get text, find presentations, create presentations, add slides, r |
| `google-tts` | `skills/google-tts/SKILL.md` | Convert documents and text to audio using Google Cloud Text-to-Speech. Use this skill when the user wants to:  |
| `imagen` | `skills/imagen/SKILL.md` | Generate images using Google Gemini's image generation capabilities. Use this skill when the user needs to cre |
| `jules` | `skills/jules/SKILL.md` | Delegate coding tasks to Google Jules AI agent for asynchronous execution. Use when user says: 'have Jules fix |
| `manus` | `skills/manus/SKILL.md` | Delegate complex, long-running tasks to Manus AI agent for autonomous execution. Use when user says 'use manus |
| `mssql` | `skills/mssql/SKILL.md` | Execute read-only SQL queries against multiple Microsoft SQL Server databases. Use when: (1) querying MSSQL/SQ |
| `mysql` | `skills/mysql/SKILL.md` | Execute read-only SQL queries against multiple MySQL databases. Use when: (1) querying MySQL databases, (2) ex |
| `notebooklm` | `skills/notebooklm/SKILL.md` | Query and manage Google NotebookLM notebooks with persistent profile auth, source sync, batch/multi queries, a |
| `outline` | `skills/outline/SKILL.md` | Search, read, and manage Outline wiki documents. Use when: (1) searching wiki for documentation, (2) reading w |
| `postgres` | `skills/postgres/SKILL.md` | Execute read-only SQL queries against multiple PostgreSQL databases. Use when: (1) querying PostgreSQL databas |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `skills/atlassian/SKILL.md` | Вложенный навык |
| `skills/azure-devops/SKILL.md` | Вложенный навык |
| `skills/deep-research/SKILL.md` | Вложенный навык |
| `skills/elevenlabs/SKILL.md` | Вложенный навык |
| `skills/gmail/SKILL.md` | Вложенный навык |
| `skills/google-calendar/SKILL.md` | Вложенный навык |
| `skills/google-chat/SKILL.md` | Вложенный навык |
| `skills/google-docs/SKILL.md` | Вложенный навык |
| `skills/google-drive/SKILL.md` | Вложенный навык |
| `skills/google-sheets/SKILL.md` | Вложенный навык |
| `skills/google-slides/SKILL.md` | Вложенный навык |
| `skills/google-tts/SKILL.md` | Вложенный навык |
| `skills/imagen/SKILL.md` | Вложенный навык |
| `skills/jules/SKILL.md` | Вложенный навык |
| `skills/manus/SKILL.md` | Вложенный навык |
| `skills/mssql/SKILL.md` | Вложенный навык |
| `skills/mysql/SKILL.md` | Вложенный навык |
| `skills/notebooklm/SKILL.md` | Вложенный навык |
| `skills/outline/SKILL.md` | Вложенный навык |
| `skills/postgres/SKILL.md` | Вложенный навык |
