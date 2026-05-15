# AI Skills Collection

> **122 AI agent skills** для chat.a.ai, Claude Code, Cline, Cursor и совместимых сред.
> Единая система с мастер-логикой разработки, quality gates и готовыми сценариями.
> Powered by Z.ai (Zhipu AI) GLM models + multi-provider support.

[![Skills](https://img.shields.io/badge/skills-122-blue)](skills/)
[![Categories](https://img.shields.io/badge/categories-12-green)](DEVELOPMENT.md)
[![Workflows](https://img.shields.io/badge/workflows-10-orange)](WORKFLOWS.md)
[![License](https://img.shields.io/badge/license-MIT-informational)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-chat.a.ai%20%2B%20Claude%20Code%20%2B%20Cline-9cf)]()

---

## Что это

Коллекция из **122 навыков (skills)** для AI-агентов, организованных в единую систему агентской разработки. Совместима с **chat.a.ai (Z.ai)**, Claude Code, Cline, Cursor, Roo Code, Kilo Code и другими агентскими платформами.

Включает:
- **Мульти-агентную оркестрацию** (`orchestrator-agent`) — 9-фазный workflow с 7 ролями
- **Методологию разработки** (`superpowers`) — 14 поднавыков (TDD, debugging, code review)
- **Spec-Driven Development** (`spec-kit`) — от GitHub, 9 slash-команд, 30+ интеграций
- **200+ агент-специалистов** (`agency-agents`) — 14 дивизионов
- **Research-инструменты** (`last30days`) — ресерч за 30 дней из 14+ источников
- **Инструменты качества** (`playwright-skill`, `coderabbit-skills`, `humanizer`)
- **Безопасность агентов** (`clawmoat`) — сканер security рисков
- **Автономный браузер** (`browser-use`) — AI-агент управляет браузером
- **Persistent Memory** (`mem0`) — graph-based память между сессиями
- **MCP-серверы** (`mcp-servers`) — 140+ интеграций (Model Context Protocol)
- **Agent Framework** (`agno-framework`) — фреймворк для мульти-агентных систем

## Быстрый старт

```bash
# 1. Клонируй
git clone https://github.com/fyh7777-jpg/ai-skills-collection.git
cd ai-skills-collection

# 2. Изучи систему
cat DEVELOPMENT.md    # Мастер-логика: архитектура, quality gates, пайплайны
cat WORKFLOWS.md      # 10 готовых сценариев с промптами
cat AGENTS.md         # Каталог всех навыков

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
| **Roo Code** | Full | AGENTS.md как context file |
| **Kilo Code** | Full | AGENTS.md как context file |
| **Codex** (OpenAI) | Partial | SKILL.md как system prompt |
| **Любой LLM** | Partial | SKILL.md содержимое как system prompt |

## Структура

```
ai-skills-collection/
├── README.md              ← Этот файл
├── AGENTS.md              ← Каталог навыков с описаниями
├── DEVELOPMENT.md         ← Мастер-логика разработки
├── WORKFLOWS.md           ← 10 готовых сценариев
├── CLAUDE.md              ← Инструкции для агента (chat.a.ai + Claude Code)
├── LICENSE                ← MIT
├── .gitignore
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
│   ├── claude-seo/            # SEO (25 поднавыков)
│   ├── email-marketing-bible/ # Email-маркетинг (908 источников)
│   └── postiz-agent/          # Публикация в 28+ каналов
```

## 12 категорий навыков

| Категория | Кол-во | Примеры |
|-----------|--------|---------|
| Кодирование и разработка | 29 | `fullstack-dev`, `angular-skills`, `terraform-skill` |
| Исследование и анализ | 13 | `last30days`, `aminer-academic-search`, `finance` |
| Качество и безопасность | 9 | `playwright-skill`, `coderabbit-skills`, `clawmoat` |
| PM и стратегия | 8 | `orchestrator-agent`, `pm-skills`, `charlie-cfo` |
| Контент и письмо | 9 | `beautiful-prose`, `blog-writer`, `translate-book` |
| Документы и визуализация | 8 | `docx`, `pdf`, `ppt`, `xlsx`, `charts` |
| Маркетинг и коммуникация | 15 | `claude-seo`, `email-marketing-bible`, `postiz-agent` |
| Медиа и генерация | 11 | `image-generation`, `video-generation`, `ASR` |
| Meta-навыки и инфраструктура | 15 | `superpowers`, `spec-kit`, `handoff`, `claude-memory` |
| Инфраструктура и интеграции | 5 | `mem0`, `mcp-servers`, `browser-use`, `agno-framework`, `clawmoat` |

Полная карта — в [DEVELOPMENT.md](DEVELOPMENT.md#карта-навыков-по-категориям).

## Как использовать

### В chat.a.ai / Z.ai

Навыки подключаются автоматически через CLAUDE.md и AGENTS.md. Просто опишите задачу — агент выберет нужный навык.

```
Используй grill-me.
Идея: генератор AI-фотосессий по фото.
Проверь аудиторию, загрузку, стиль, результат, оплату.
```

### В Claude Code / Cline / Cursor

```
Используй playwright-skill.
Открой http://localhost:3000 и проверь десктоп и мобильную версию.
```

### В любом AI-агенте

1. Открой `skills/<skill-name>/SKILL.md`
2. Скопируй содержимое как system prompt
3. Или загрузите весь репозиторий в workspace агента
4. AGENTS.md + CLAUDE.md обеспечат контекст автоматически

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
| + 108 навыков из awesome-agent-skills и других источников |

## Лицензия

MIT — см. [LICENSE](LICENSE).

---

*Создано в chat.a.ai (Z.ai) с помощью AI-агентской разработки. Полная логика — в [DEVELOPMENT.md](DEVELOPMENT.md).*
