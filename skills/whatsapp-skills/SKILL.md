---
name: whatsapp-skills
description: >
  Bundle of 3 nested skills. automate-whatsapp: Build WhatsApp automations
  with Kapso workflows: configure WhatsApp triggers, edit workflow graphs,
  manage executions, deploy functions, and use integrate-whatsapp: Connect
  WhatsApp to your product with Kapso: onboard customers with setup links,
  detect connections, receive events via webhooks, and send observe-whatsapp:
  Observe and troubleshoot WhatsApp in Kapso: debug message delivery, inspect
  webhook deliveries/retries, triage API errors, and run health checks. Use
  when Use when user needs whatsapp skills: open exactly one nested SKILL.md
  below.
version: 1.0.0
tags: [bundle, whatsapp, skills]
trigger: whatsapp-skills, automate-whatsapp, integrate-whatsapp, observe-whatsapp
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# whatsapp-skills — индекс бандла

Это **не один навык**, а пакет из 3 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй whatsapp-skills.
[Задача; нужен вложенный навык: automate-whatsapp]
```

## Пример

### Вход
```
Используй whatsapp-skills.
Нужно: automate-whatsapp.
```

### Выход
Открыт один вложенный SKILL.md из таблицы ниже; работа идёт по нему.

## Точки входа пакета

- `README.md` — точка входа пакета (README.md)

## Вложенные навыки

| Навык | Путь | Что делает |
|-------|------|------------|
| `automate-whatsapp` | `skills/automate-whatsapp/SKILL.md` | Build WhatsApp automations with Kapso workflows: configure WhatsApp triggers, edit workflow graphs, manage exe |
| `integrate-whatsapp` | `skills/integrate-whatsapp/SKILL.md` | Connect WhatsApp to your product with Kapso: onboard customers with setup links, detect connections, receive e |
| `observe-whatsapp` | `skills/observe-whatsapp/SKILL.md` | Observe and troubleshoot WhatsApp in Kapso: debug message delivery, inspect webhook deliveries/retries, triage |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `skills/automate-whatsapp/SKILL.md` | Вложенный навык |
| `skills/integrate-whatsapp/SKILL.md` | Вложенный навык |
| `skills/observe-whatsapp/SKILL.md` | Вложенный навык |
