# CLAUDE.md — Инструкции для AI-агента

## Проект

Репозиторий `ai-skills-collection` — коллекция из 122 навыков для AI-агентов с полной системой агентской разработки. Работает на **chat.a.ai (Z.ai)**, Claude Code, Cline, Cursor и совместимых платформах.

## Платформа

Текущая среда: **Z.ai (Zhipu AI)** — `z-ai-web-dev-sdk`.
- Модели: GLM-5, GLM-4.7 (чат), GLM vision (изображения), Pony Alpha (генерация изображений)
- SDK: `z-ai-web-dev-sdk` — chat, vision, tts, asr, image-gen, video-gen, web-search, page-reader
- Config: `.z-ai-config` (baseUrl, apiKey, chatId)

## Ключевые файлы

| Файл | Зачем |
|------|-------|
| `AGENTS.md` | Каталог навыков — когда нужен навык, смотри сюда |
| `DEVELOPMENT.md` | Мастер-логика — как система работает, quality gates, пайплайны |
| `WORKFLOWS.md` | Готовые сценарии — пошаговые промпты для типовых задач |
| `skills/` | Все 122 навыка — каждый в своей директории с SKILL.md |
| `README.md` | Описание проекта для GitHub |
| `SKILL.md` | SKILL.md стандарт (agentskills.io) — репозиторийный индекс |
| `CONTRIBUTING.md` | Как добавить новый навык |
| `catalog.json` | Машинночитаемый индекс всех навыков |

## Конвенции

- **Язык:** Русский (пользователь общается на русском)
- **Навыки** находятся в `skills/<name>/SKILL.md` — читай оттуда инструкции
- **Не создавай новые навыки** без запроса пользователя — используй существующие
- **Не изменяй** файлы в `skills/` без явного запроса
- **Кросс-ссылки:** при упоминании навыка ссылайся на AGENTS.md
- **Z.ai SDK:** используй `z-ai-web-dev-sdk` для API-вызовов (chat, vision, image-gen, video-gen, tts, asr, web-search, page-reader)
- **CLI tools:** `z-ai-generate` для генерации изображений, `z-ai` для CLI-доступа к моделям

## Как выбирать навык

1. Прочитай запрос пользователя
2. Определи тип задачи (код / ресерч / маркетинг / документы / QA)
3. Найди навык в AGENTS.md или DEVELOPMENT.md (матрица принятия решений)
4. Загрузи SKILL.md и следуй инструкциям

## Core навыки (используй чаще всего)

- `orchestrator-agent` — сложные задачи, мульти-агентная работа
- `superpowers` — методология разработки (TDD, plans, debugging)
- `spec-kit` — спецификации → код
- `fullstack-dev` — Next.js приложения
- `playwright-skill` — браузерное тестирование
- `coderabbit-skills` — code review
- `grill-me` — проверка идей
- `handoff` — контекст между сессиями
- `mem0` — persistent memory (память между сессиями)
- `clawmoat` — сканер безопасности агентов
- `browser-use` — автономный браузерный агент
- `mcp-servers` — MCP-интеграции (140+ серверов)
- `TTS` — Text-to-speech генерация

## Новые навыки (v2)

| Навык | Для чего | Когда использовать |
|-------|----------|-------------------|
| `clawmoat` | Security сканер для агентов | Перед деплоем, при создании новых навыков |
| `browser-use` | Автономный браузерный агент | Когда Playwright недостаточно (автономный веб-серфинг) |
| `mem0` | Persistent graph-based память | Между сессиями — запоминать предпочтения, паттерны |
| `mcp-servers` | MCP-интеграции | GitHub, Slack, DB, поиск — через Model Context Protocol |
| `agno-framework` | Мульти-агентный фреймворк | Создание кастомных агентных систем |

## Quality Gates

Перед любым коммитом:
1. Self-Refine пройден (минимум 1 цикл)
2. Форматирование и линтинг пройдены
3. Код соответствует спецификации
4. `clawmoat` — проверка безопасности (при создании навыков)

## Стандарты и безопасность

- **SKILL.md стандарт** — навыки следуют https://agentskills.io/specification (Anthropic, OpenAI, Google)
- **OWASP AST10** — ориентируемся на https://owasp.org/www-project-agentic-skills-top-10
- **MCP** — Model Context Protocol для интеграций (140+ серверов через mcp-servers)
- **SemVer** — версионирование навыков: MAJOR.MINOR.PATCH

## Z.ai API Quick Reference

```javascript
import ZAI from 'z-ai-web-dev-sdk';
const zai = await ZAI.create();

// Чат
const chat = await zai.chat.completions.create({
  messages: [{ role: 'user', content: 'Hello' }]
});

// Генерация изображений
const image = await zai.images.generations.create({
  prompt: 'A beautiful landscape', size: '1024x1024'
});

// Web поиск
const search = await zai.functions.invoke('web_search', {
  query: 'AI agent trends 2026', num: 10
});

// Чтение веб-страниц
const page = await zai.functions.invoke('page_reader', {
  url: 'https://example.com'
});
```

## Антипаттерны

- Не пропускай фазы воркфлоу
- Не пиши код без спецификации
- Не коммить без тестов
- Не используй "think step by step"
- Не доверяй AI-тексту без humanizer
- Не забывай сохранять контекст через `handoff` / `mem0`

## Маркетплейсы (публикация)

Навыки можно публиковать на:
- **Agensi** (agensi.io) — SKILL.md + MCP discovery
- **MCP Market** (mcpmarket.com) — Claude Code commands & plugins
- **Sundial** (sundialhub.com) — versioning + security
- **ClaudeSkills.info** (claudeskills.info) — curated directory

## Фреймворки (оркестрация)

| Фреймворк | Навык | Статус |
|-----------|-------|--------|
| OpenAI Agents SDK | `orchestrator-agent/frameworks/openai_agents_sdk.py` | Ready |
| CrewAI | `orchestrator-agent/frameworks/crewai.py` | Ready |
| LangGraph | `orchestrator-agent/frameworks/langgraph.py` | Ready |
| Google ADK | Native SKILL.md | Planned |
| Mastra | — | Planned |
