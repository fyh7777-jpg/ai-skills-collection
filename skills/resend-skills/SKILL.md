---
name: resend-skills
description: >
  Bundle index: 5 nested skills (agent-email-inbox, email-best-practices,
  react-email, resend-cli, resend). Use when the user needs one of these
  skills or mentions resend skills: open exactly one nested SKILL.md from the
  table below.
version: 1.0.0
tags: [bundle, resend, skills]
trigger: resend-skills, agent-email-inbox, email-best-practices, react-email, resend-cli, resend
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# resend-skills — индекс бандла

Это **не один навык**, а пакет из 5 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй resend-skills.
[Задача; нужен вложенный навык: agent-email-inbox]
```

## Пример

### Вход
```
Используй resend-skills.
Нужно: agent-email-inbox.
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
| `agent-email-inbox` | `skills/agent-email-inbox/SKILL.md` | Use when building any system where email content triggers actions — AI agent inboxes, automated support handle |
| `email-best-practices` | `skills/email-best-practices/SKILL.md` | Use when building email features, emails going to spam, high bounce rates, setting up SPF/DKIM/DMARC authentic |
| `react-email` | `skills/react-email/SKILL.md` | Use when building HTML email templates with React components, adding a visual email editor to an application u |
| `resend-cli` | `skills/resend-cli/SKILL.md` | Operate the Resend platform from the terminal — send emails (including React Email .tsx templates via --react- |
| `resend` | `skills/resend/SKILL.md` | Use when working with the Resend email API — sending transactional emails (single or batch), receiving inbound |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `skills/agent-email-inbox/SKILL.md` | Вложенный навык |
| `skills/email-best-practices/SKILL.md` | Вложенный навык |
| `skills/react-email/SKILL.md` | Вложенный навык |
| `skills/resend-cli/SKILL.md` | Вложенный навык |
| `skills/resend/SKILL.md` | Вложенный навык |
