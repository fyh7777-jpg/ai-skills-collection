# AI Skills Collection

> **117 AI agent skills** для Claude Code, Claude.ai и совместимых сред.
> Единая система с мастер-логикой разработки, quality gates и готовыми сценариями.

[![Skills](https://img.shields.io/badge/skills-117-blue)](skills/)
[![Categories](https://img.shields.io/badge/categories-11-green)](DEVELOPMENT.md)
[![Workflows](https://img.shields.io/badge/workflows-10-orange)](WORKFLOWS.md)
[![License](https://img.shields.io/badge/license-MIT-informational)](LICENSE)

---

## Что это

Коллекция из **117 навыков (skills)** для AI-агентов, организованных в единую систему агентской разработки. Каждый навык — это набор инструкций, который AI-агент загружает по запросу для выполнения специализированной задачи.

Включает:
- **Мульти-агентную оркестрацию** (`orchestrator-agent`) — 9-фазный workflow с 7 ролями
- **Методологию разработки** (`superpowers`) — 14 поднавыков (TDD, debugging, code review)
- **Spec-Driven Development** (`spec-kit`) — от GitHub, 9 slash-команд, 30+ интеграций
- **200+ агент-специалистов** (`agency-agents`) — 14 дивизионов
- **Research-инструменты** (`last30days`) — ресерч за 30 дней из 14+ источников
- **Инструменты качества** (`playwright-skill`, `coderabbit-skills`, `humanizer`)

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

## Структура

```
ai-skills-collection/
├── README.md              ← Этот файл
├── AGENTS.md              ← Каталог навыков с описаниями
├── DEVELOPMENT.md         ← Мастер-логика разработки
├── WORKFLOWS.md           ← 10 готовых сценариев
├── CLAUDE.md              ← Инструкции для Claude Code
├── LICENSE                ← MIT
├── skills/
│   ├── orchestrator-agent/    # Мульти-агентная оркестрация (7 ролей, 9 фаз)
│   ├── superpowers/           # 14 поднавыков разработки
│   ├── spec-kit/              # Spec-Driven Development (GitHub)
│   ├── agency-agents/         # 200+ агентов-специалистов (14 дивизионов)
│   ├── last30days/            # Ресерч за 30 дней (14+ источников)
│   ├── fullstack-dev/         # Next.js 16 + TypeScript + Tailwind
│   ├── playwright-skill/      # Браузерное тестирование
│   ├── skill-creator-anthropic/  # Создание навыков с evals
│   ├── ... (109 других навыков)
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

## 11 категорий навыков

| Категория | Кол-во | Примеры |
|-----------|--------|---------|
| Кодирование и разработка | 29 | `fullstack-dev`, `angular-skills`, `terraform-skill` |
| Исследование и анализ | 13 | `last30days`, `aminer-academic-search`, `finance` |
| Качество и безопасность | 9 | `playwright-skill`, `coderabbit-skills`, `humanizer` |
| PM и стратегия | 8 | `orchestrator-agent`, `pm-skills`, `charlie-cfo` |
| Контент и письмо | 9 | `beautiful-prose`, `blog-writer`, `translate-book` |
| Документы и визуализация | 8 | `docx`, `pdf`, `ppt`, `xlsx`, `charts` |
| Маркетинг и коммуникация | 15 | `claude-seo`, `email-marketing-bible`, `postiz-agent` |
| Медиа и генерация | 11 | `image-generation`, `video-generation`, `ASR` |
| Meta-навыки и инфраструктура | 15 | `superpowers`, `spec-kit`, `handoff`, `claude-memory` |

Полная карта — в [DEVELOPMENT.md](DEVELOPMENT.md#карта-навыков-по-категориям).

## Как использовать

### В Claude Code / Claude.ai

```
Используй grill-me.
Идея: генератор AI-фотосессий по фото.
Проверь аудиторию, загрузку, стиль, результат, оплату.
```

### В любом AI-агенте

1. Открой `skills/<skill-name>/SKILL.md`
2. Скопируй содержимое как system prompt
3. Агент будет следовать инструкциям навыка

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
| Pre-Merge | До мержа | `coderabbit-skills`, `playwright-skill` |
| Pre-Deploy | До деплоя | `skill-vetter`, `app-store-preflight` |
| Post-Delivery | После | `handoff`, `claude-memory` |

Подробно: [DEVELOPMENT.md](DEVELOPMENT.md#quality-gates)

## Источники

Навыки собраны из:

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
| `product-manager-skills-deanpeters` | VoltAgent | MIT |
| + 107 навыков из awesome-agent-skills и других источников |

## Лицензия

MIT — см. [LICENSE](LICENSE).

---

*Создано с помощью AI-агентской разработки. Полная логика — в [DEVELOPMENT.md](DEVELOPMENT.md).*
