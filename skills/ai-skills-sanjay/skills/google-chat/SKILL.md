---
name: google-chat
description: |
  Interact with Google Chat - list spaces, send messages, read conversations, and manage DMs.
  Use when user asks to: send a message on Google Chat, read chat messages, list chat spaces,
  find a chat room, send a DM, or create a new chat space. Lightweight alternative to full
  Google Workspace MCP server with standalone OAuth authentication.
license: Apache-2.0
metadata:
  author: sanjay3290
  version: "1.0"
version: 1.0.0
tags: [google, chat, ai-skill]
trigger: google-chat, google, chat
tools: []
---

# Google Chat

Lightweight Google Chat integration with standalone OAuth authentication. No MCP server required.

> **⚠️ Requires Google Workspace account.** Personal Gmail accounts are not supported.

## First-Time Setup

Authenticate with Google (opens browser):
```bash
python scripts/auth.py login
```

Check authentication status:
```bash
python scripts/auth.py status
```

Logout when needed:
```bash
python scripts/auth.py logout
```

## Commands

All operations via `scripts/chat.py`. Auto-authenticates on first use if not logged in.

```bash
# List all spaces you're a member of
python scripts/chat.py list-spaces

# Find a space by name
python scripts/chat.py find-space "Project Alpha"

# Get messages from a space
python scripts/chat.py get-messages spaces/AAAA123 --limit 10

# Send a message to a space
python scripts/chat.py send-message spaces/AAAA123 "Hello team!"

# Send a message with file attachment
python scripts/chat.py send-message spaces/AAAA123 "Here's the report" --attachment /path/to/file.pdf

# Send a direct message
python scripts/chat.py send-dm user@example.com "Hey, quick question..."

# Send a DM with file attachment
python scripts/chat.py send-dm user@example.com "Please review" --attachment /path/to/file.pdf

# Find or create DM space with someone
python scripts/chat.py find-dm user@example.com

# List threads in a space
python scripts/chat.py list-threads spaces/AAAA123

# Create a new space with members
python scripts/chat.py setup-space "New Project" user1@example.com user2@example.com
```

## Space Name Format

Google Chat uses `spaces/AAAA123` format. Get space names from `list-spaces` or `find-space`.

## Token Management

Tokens stored securely using the system keyring:
- **macOS**: Keychain
- **Windows**: Windows Credential Locker
- **Linux**: Secret Service API (GNOME Keyring, KDE Wallet, etc.)

Service name: `google-chat-skill-oauth`

Automatically refreshes expired tokens using Google's cloud function.

## Как использовать

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
```
Используй google-chat.
[Опиши задачу и входные данные здесь.]
```

## Пример

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
### Вход
```
Используй google-chat.
Реши задачу в области «google chat» по запросу ниже.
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
| `scripts/` | Скрипты автоматизации |
| `README.md` | Описание пакета |
