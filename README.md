# AI Skills Collection

> **136 top-level AI agent skills (687 SKILL.md всего)** для chat.a.ai, Claude Code, Cursor, Windsurf, Cline, Gemini CLI и совместимых платформ.
> Единая система с мастер-логикой разработки, quality gates, мульти-агентной оркестрацией и готовыми сценариями.
> Powered by Z.ai (Zhipu AI) GLM models + multi-provider support.
> Следует стандарту [Agent Skills Specification](https://agentskills.io/specification).

[![Skills](https://img.shields.io/badge/skills-136-blue)](skills/)
[![Categories](https://img.shields.io/badge/categories-10-green)](DEVELOPMENT.md)
[![Workflows](https://img.shields.io/badge/workflows-10-orange)](WORKFLOWS.md)
[![License](https://img.shields.io/badge/license-MIT-informational)](LICENSE)
[![SKILL.md Standard](https://img.shields.io/badge/standard-SKILL.md%20v1.0-purple)](https://agentskills.io/specification)
[![OWASP AST10](https://img.shields.io/badge/security-OWASP%20AST10-red)](https://owasp.org/www-project-agentic-skills-top-10)
[![Platform](https://img.shields.io/badge/platform-chat.a.ai%20%7C%20Claude%20Code%20%7C%20Cursor%20%7C%20Windsurf-9cf)]()

---

## Что это

Коллекция из **136 топ-левел навыков** (87 leaf · 47 bundle · 2 сабмодуля; всего 687 `SKILL.md` с вложенными) для AI-агентов, организованных в единую систему агентской разработки. Соответствует **SKILL.md стандарту** (agentskills.io) — работает на chat.a.ai (Z.ai), Claude Code, Cline, Cursor, Windsurf, Roo Code, Kilo Code, Gemini CLI, JetBrains и других SKILL.md-совместимых платформах.

### Ключевые возможности

- **SKILL.md стандарт** — каждая директория навыка содержит `SKILL.md` с YAML frontmatter, совместимый с Claude Code, Cursor, Windsurf, Copilot и 12+ инструментами
- **Мульти-агентная оркестрация** (`orchestrator-agent`) — 9-фазный workflow с 7 ролями, поддерживает OpenAI Agents SDK, CrewAI, LangGraph
- **Методология разработки** (`superpowers`) — 14 поднавыков (TDD, debugging, code review, git worktrees)
- **Spec-Driven Development** (`spec-kit`) — от GitHub, 9 slash-команд, 30+ интеграций
- **200+ агент-специалистов** (`agency-agents`) — 14 дивизионов
- **Research-инструменты** (`last30days`) — ресерч за 30 дней из 14+ источников
- **Quality Gates** — 5-уровневая система верификации с OWASP AST10 security
- **MCP-интеграции** (`mcp-servers`) — 140+ серверов через Model Context Protocol
- **Persistent Memory** (`mem0`) — graph-based память между сессиями
- **Security** (`clawmoat`) — сканер безопасности агентов + `skill-vetter`

## Быстрый старт

```bash
# 1. Клонируй
git clone https://github.com/fyh7777-jpg/ai-skills-collection.git
cd ai-skills-collection

# 2. Изучи систему
cat START_HERE.md     # Вход за 60 секунд: протокол + таблица решений (читай ТОЛЬКО это на старте)
python3 scripts/route.py "<твоя задача>"   # подобрать навык без чтения каталогов
cat DEVELOPMENT.md    # Справочник: мастер-логика, quality gates, пайплайны (по необходимости)

# 3. Установи Playwright (для тестирования)
cd skills/playwright-skill && npm run setup
```

## Совместимость с платформами

| Платформа | Статус | Как использовать |
|-----------|--------|------------------|
| **chat.a.ai** (Z.ai) | Native | CLAUDE.md + SKILL.md + AGENTS.md загружаются автоматически |
| **Claude Code** | Full | `claude` CLI с project root |
| **Cline** | Full | Z.ai provider: `docs.cline.bot/provider-config/zai` |
| **Cursor** | Full | `.cursorrules` + AGENTS.md |
| **Windsurf** | Full | `.windsurf/mcp.json` + AGENTS.md |
| **Roo Code** | Full | AGENTS.md как context file |
| **Kilo Code** | Full | AGENTS.md как context file |
| **Gemini CLI** | Full | SKILL.md стандарт (Google ADK) |
| **JetBrains** | Full | Skills Manager plugin + SKILL.md |
| **Codex** (OpenAI) | Full | SKILL.md как system prompt |
| **Любой LLM** | Partial | SKILL.md содержимое как system prompt |

## Структура

```
ai-skills-collection/
├── SKILL.md                   ← SKILL.md стандарт (agentskills.io)
├── README.md                  ← Этот файл
├── START_HERE.md              ← Точка входа агента за 60 секунд
├── AGENTS.md                  ← Тонкий роутер
├── CATALOG.md                 ← Сгенерированный каталог (не редактировать)
├── DEVELOPMENT.md             ← Мастер-логика разработки
├── WORKFLOWS.md               ← 10 готовых сценариев
├── CONTRIBUTING.md            ← Как добавить новый навык
├── CLAUDE.md                  ← Инструкции для агента (chat.a.ai + Claude Code)
├── catalog.json               ← Машинночитаемый индекс навыков
├── LICENSE                    ← MIT
├── .gitignore
├── .github/
│   └── workflows/
│       └── validate-skills.yml ← CI: валидация навыков
├── skills/
│   ├── orchestrator-agent/    # Мульти-агентная оркестрация (7 ролей, 9 фаз)
│   ├── superpowers/           # 14 поднавыков разработки
│   ├── spec-kit/              # Spec-Driven Development (GitHub)
│   ├── agency-agents/         # 200+ агентов-специалистов (14 дивизионов)
│   ├── last30days/            # Ресерч за 30 дней (14+ источников)
│   ├── clawmoat/              # Сканер безопасности агентов
│   ├── browser-use/           # Автономный браузерный агент
│   ├── mem0/                  # Persistent graph-based память
│   ├── mcp-servers/           # MCP-серверы (140+ интеграций)
│   ├── agno-framework/        # Мульти-агентный фреймворк
│   ├── fullstack-dev/         # Next.js 16 + TypeScript + Tailwind
│   ├── playwright-skill/      # Браузерное тестирование
│   ├── skill-creator-anthropic/  # Создание навыков с evals
│   ├── docx/                  # Word документы
│   ├── pdf/                   # PDF документы
│   ├── ppt/                   # PowerPoint
│   ├── xlsx/                  # Excel таблицы
│   ├── charts/                # Графики и диаграммы
│   ├── image-generation/      # Генерация изображений
│   ├── video-generation/      # Генерация видео
│   ├── TTS/                   # Text-to-speech
│   ├── ASR/                   # Speech-to-text
│   ├── VLM/                   # Vision-Language Model
│   ├── LLM/                   # Chat completions
│   ├── claude-seo/            # SEO (25 поднавыков)
│   ├── email-marketing-bible/ # Email-маркетинг (908 источников)
│   ├── postiz-agent/          # Публикация в 28+ каналов
│   └── ... (136 топ-левел всего)
```

## 10 категорий навыков (136 топ-левел)

| Категория | Кол-во | Примеры |
|-----------|--------|---------|
| Кодирование и разработка | 30 | `fullstack-dev`, `angular-skills`, `terraform-skill` |
| Исследование и анализ | 14 | `last30days`, `aminer-academic-search`, `finance` |
| Качество и безопасность | 7 | `playwright-skill`, `coderabbit-skills`, `clawmoat` |
| PM и стратегия | 8 | `orchestrator-agent`, `pm-skills`, `charlie-cfo` |
| Контент и письмо | 9 | `beautiful-prose`, `blog-writer`, `translate-book` |
| Документы и визуализация | 10 | `docx`, `pdf`, `ppt`, `xlsx`, `charts` |
| Маркетинг и коммуникация | 15 | `claude-seo`, `email-marketing-bible`, `postiz-agent` |
| Медиа и генерация | 10 | `image-generation`, `video-generation`, `asr`, `tts` |
| Meta-навыки | 20 | `superpowers`, `spec-kit`, `handoff`, `claude-memory` |
| Инфраструктура и интеграции | 6 | `mem0`, `mcp-servers`, `browser-use`, `agno-framework` |

Полная карта — в [DEVELOPMENT.md](DEVELOPMENT.md#карта-навыков-по-категориям).

## Как использовать

### В chat.a.ai / Z.ai

Агент стартует с `START_HERE.md`, подбирает навык через `python3 scripts/route.py "<задача>"` и читает ровно один найденный `SKILL.md`.

```
Используй grill-me.
Идея: генератор AI-фотосессий по фото.
Проверь аудиторию, загрузку, стиль, результат, оплату.
```

### В Claude Code / Cursor / Windsurf

```
Используй playwright-skill.
Открой http://localhost:3000 и проверь десктоп и мобильную версию.
```

### В любом AI-агенте (SKILL.md стандарт)

1. Открой `skills/<skill-name>/SKILL.md`
2. YAML frontmatter содержит metadata (name, description, trigger, tools)
3. Markdown body — инструкции для агента
4. Работает как в Claude Code, так и в Cursor, Windsurf, Gemini CLI, JetBrains

### Готовые сценарии

См. [WORKFLOWS.md](WORKFLOWS.md) — 10 пошаговых рецептов:

1. Новый проект с нуля
2. Code review и багфикс
3. Создание документации
4. Маркетинговая кампания
5. Mobile App (iOS)
6. Научная работа
7. Мульти-агентная оркестрация
8. Создание нового навыка
9. Автоматизация рутины
10. Аудит проекта

## Мастер-воркфлоу

```
GATHER → DECOMPOSE → DEBATE → DELEGATE → EXECUTE → REFLECT → SYNTHESIZE → VERIFY → DELIVER
```

Подробно: [DEVELOPMENT.md](DEVELOPMENT.md#мастер-воркфлоу-разработки)

## Quality Gates

| Gate | Когда | Инструменты |
|------|-------|-------------|
| Pre-Development | До кода | `grill-me`, `last30days`, `spec-kit` |
| Pre-Commit | До коммита | `superpowers`, Self-Refine |
| Pre-Merge | До мержа | `coderabbit-skills`, `playwright-skill`, `clawmoat` |
| Pre-Deploy | До деплоя | `skill-vetter`, `app-store-preflight` |
| Post-Delivery | После | `handoff`, `mem0` (persistent memory) |

Подробно: [DEVELOPMENT.md](DEVELOPMENT.md#quality-gates)

## SKILL.md Стандарт

Этот репозиторий следует [Agent Skills Specification](https://agentskills.io/specification) — открытому стандарту от Anthropic, принятому OpenAI, Google, JetBrains и другими платформами. Каждый навык содержит `SKILL.md` файл с YAML frontmatter:

```yaml
---
name: skill-name
description: Brief description
version: 1.0.0
tags: [tag1, tag2]
trigger: keywords that activate this skill
tools: [required tools]
---
# Skill instructions body
```

Это гарантирует кроссплатформенную совместимость — навык, созданный для Claude Code, работает в Cursor, Windsurf, Gemini CLI и других SKILL.md-совместимых инструментах.

## OWASP AST10 Security

Репозиторий ориентирован на безопасность агентов и следует рекомендациям [OWASP Agentic Skills Top 10](https://owasp.org/www-project-agentic-skills-top-10):

- `clawmoat` — сканер security рисков агентов
- `skill-vetter` — проверка навыков перед установкой
- `ffuf-skill` — фаззинг и уязвимости
- Quality Gate 4 (Pre-Deploy) — обязательная security проверка

## Z.ai SDK (встроен)

Этот репозиторий использует `z-ai-web-dev-sdk` для доступа к AI-моделям GLM:

| API | Метод |
|-----|-------|
| Чат | `zai.chat.completions.create()` |
| Vision | `zai.chat.completions.createVision()` |
| TTS | `zai.audio.tts.create()` |
| ASR | `zai.audio.asr.create()` |
| Image Gen | `zai.images.generations.create()` |
| Video Gen | `zai.video.generations.create()` |
| Web Search | `zai.functions.invoke('web_search')` |
| Page Reader | `zai.functions.invoke('page_reader')` |

CLI: `z-ai chat` / `z-ai image` / `z-ai tts` / `z-ai asr` / `z-ai video`

## Экосистема и маркетплейсы

Навыки из этого репозитория могут быть опубликованы на:

| Маркетплейс | URL | Описание |
|-------------|-----|----------|
| **Agensi** | [agensi.io](https://www.agensi.io) | SKILL.md + MCP discovery |
| **MCP Market** | [mcpmarket.com](https://mcpmarket.com) | Claude Code commands & plugins |
| **Sundial** | [sundialhub.com](https://sundialhub.com) | Versioning + security |
| **JetBrains Skills** | [github.com/JetBrains/skills](https://github.com/JetBrains/skills) | JetBrains-verified |
| **ClaudeSkills.info** | [claudeskills.info](https://claudeskills.info) | Curated directory |

## Источники

Навыки собраны из открытых источников:

| Навык | Автор | Лицензия |
|-------|-------|----------|
| `grill-me` | mattpocock | MIT |
| `superpowers` | obra | MIT |
| `skill-creator-anthropic` | anthropics | Apache 2.0 |
| `last30days` | mvanhorn | MIT |
| `handoff` | ykdojo | MIT |
| `playwright-skill` | lackeyjb | MIT |
| `obsidian-skills` | kepano | MIT |
| `spec-kit` | github | MIT |
| `agency-agents` | msitarzewski | MIT |
| `clawmoat` | darfaz | MIT |
| `browser-use` | browser-use | MIT |
| `mem0` | mem0ai | MIT |
| `mcp-servers` | modelcontextprotocol | MIT |
| `agno-framework` | agno-agi | MIT |
| + 110 навыков из awesome-agent-skills и других источников |

## Лицензия

MIT — см. [LICENSE](LICENSE).

## Участие

См. [CONTRIBUTING.md](CONTRIBUTING.md) — как добавить новый навык, шаблон SKILL.md, quality checklist.

---

*Создано в chat.a.ai (Z.ai) с помощью AI-агентской разработки. Полная логика — в [DEVELOPMENT.md](DEVELOPMENT.md).*
