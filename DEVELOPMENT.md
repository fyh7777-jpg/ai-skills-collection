# DEVELOPMENT.md — Мастер-логика агентской разработки

> **Полное руководство по использованию репозитория `ai-skills-collection` для агентской разработки.**
> Объединяет 136 индексированных навыков (122 основных + 14 дополнений в catalog.json) в единую систему с чёткими сценариями, пайплайнами и quality gates.

---

## Выбор навыков и установка (обновлено 2026-12-30)

- Источник количества — `catalog.json`: 136 индексированных навыков; 122 входят в исходную ручную классификацию, ещё 14 перечислены в `new_skills_2026_12`.
- Выбирай 1–3 навыка по конкретному барьеру. Навык не добавляет права, инструменты, модель, сетевой доступ или облачную машину.
- Для Codex используй официальный `skills` CLI с Node.js 22.20+. Установка по умолчанию проектная; глобальная — только когда это действительно нужно. Не используй `--all`.
- Для обычной сложной разработки достаточно `grill-lite` + 3–5 отдельных Superpowers навыков. Для read-only и простых правок не запускай полный orchestrator/SDD pipeline.
- Не ставь lifecycle hooks и always-on injection без чтения их кода и проверки влияния на subagents. Ponytail hooks — отдельный plugin, не эквивалент одного SKILL.md.
- Сохраняй один источник решений: существующие Notion/ADR/handoff. Не создавай второй glossary/decision log без явной необходимости.

```bash
# из корня проекта, Node.js >= 22.20
DISABLE_TELEMETRY=1 npx skills add fyh7777-jpg/ai-skills-collection --skill grill-lite -a codex
DISABLE_TELEMETRY=1 npx skills add obra/superpowers --skill test-driven-development --skill systematic-debugging --skill verification-before-completion --skill writing-plans --skill requesting-code-review -a codex
```

## Содержание

1. [Философия](#философия)
2. [Архитектура системы](#архитектура-системы)
3. [Карта навыков по категориям](#карта-навыков-по-категориям)
4. [Мастер-воркфлоу разработки](#мастер-воркфлоу-разработки)
5. [Quality Gates](#quality-gates)
6. [Оркестрация: какой навык — когда](#оркестрация-какой-навык--когда)
7. [Пайплайны по типам задач](#пайплайны-по-типам-задач)
8. [Конфигурация среды](#конфигурация-среды)
9. [Антипаттерны и запреты](#антипаттерны-и-запреты)
10. [Чеклист готовности проекта](#чеклист-готовности-проекта)

---

## Философия

### Три принципа

1. **Специализация > универсальность**. Каждый навык решает одну задачу отлично, а не десять — посредственно. Агент должен делегировать нужному навыку, а не пытаться сделать всё сам.

2. **Spec-first > Code-first**. Сначала спецификация (что и зачем), потом реализация (как). `spec-kit` + `superpowers/writing-plans` полезны для нетривиальных фич и архитектурных изменений; для read-only, перевода и маленькой локальной правки этот пролог пропускай.

3. **Verify > Trust**. Ни один сгенерированный артефакт не идёт в продакшн без верификации. `playwright-skill` для UI, `coderabbit-skills` для кода, `humanizer` для текста — quality gates на каждом этапе.

### Семь паттернов агентской работы (2026 standard)

| Паттерн | Когда использовать | Навыки из репозитория |
|---------|-------------------|----------------------|
| **Prompt Chaining** | Линейные пайплайны (A→B→C) | `superpowers/executing-plans`, `spec-kit/workflows` |
| **Routing** | Разные задачи → разные агенты | `superpowers/dispatching-parallel-agents`, `context-engineering-kit` |
| **Parallelization** | Независимые подзадачи | `superpowers/dispatching-parallel-agents`, `orchestrator-agent` |
| **Orchestrator-Workers** | Сложные проекты с декомпозицией | `orchestrator-agent`, `agency-agents`, `superpowers` |
| **Evaluator-Optimizer** | Итеративное улучшение качества | `orchestrator-agent/REFLECT`, `skill-creator-anthropic/evals`, `humanizer` |
| **ReAct (Reason+Act)** | Отладка, исследования, интерактив | `superpowers/systematic-debugging`, `last30days` |
| **Multi-Agent Debate** | Критические решения, архитектура | `orchestrator-agent/DEBATE`, `grill-me` |

---

## Архитектура системы

### Уровни абстракции

```
┌─────────────────────────────────────────────────────┐
│                   ОРКЕСТРАТОР                       │
│  (orchestrator-agent + superpowers)                 │
│  Декомпозиция → Делегирование → Контроль            │
├─────────────┬──────────┬──────────┬────────────────┤
│  СПЕЦИА-    │  КОДИ-    │  КАЧЕ-   │  АУКСИ-       │
│  ЛИЗАЦИЯ    │  РОВАНИЕ  │  СТВО    │  ЛИАРНЫЕ      │
├─────────────┼──────────┼──────────┼────────────────┤
│ spec-kit    │fullstack- │playwright│  charts        │
│ writing-    │  dev      │coderabbit│  docx/pdf/xlsx │
│  plans      │angular    │skill-    │  web-search    │
│ pm-skills   │  -skills  │  vetter  │  last30days    │
│ grill-me    │terraform  │humanizer │  image-gen     │
│ product-    │redis/aws  │app-store │  ppt/frontend- │
│  manager    │rails-upgrade│-preflight│  slides       │
│             │           │          │  translator    │
├─────────────┴──────────┴──────────┴────────────────┤
│              ИНФРАСТРУКТУРА                         │
│  handoff · claude-memory · claude-seo · obsidian    │
│  linear-skill · git-worktrees · checkpoints         │
└─────────────────────────────────────────────────────┘
```

### Три тира навыков

**Tier 1 — Core (набор кандидатов; выбирай по типу задачи, не загружай все автоматически):**

| Навык | Роль в пайплайне |
|-------|------------------|
| `orchestrator-agent` | Координатор: декомпозиция, назначение, верификация |
| `superpowers` | Методология: план → реализация → проверка → merge |
| `spec-kit` | Спецификации: executable specs → код из спецификаций |
| `handoff` | Персистентность: перенос контекста между сессиями |
| `playwright-skill` | QA: автоматическое тестирование в браузере |
| `coderabbit-skills` | Code review: автоматический ревью кода |
| `writing-plans` | Планирование: детальные планы с задачами по 2-5 минут |

**Tier 2 — Domain (подключаются по типу проекта):**

| Домен | Навыки |
|-------|--------|
| Frontend | `fullstack-dev`, `angular-skills`, `ui-skills-ibelick`, `ui-ux-pro-max`, `web-shader-extractor` |
| Backend | `redis-skills`, `aws-skills`, `terraform-skill`, `qdrant-skills`, `rails-upgrade` |
| Mobile | `ios-simulator`, `ios-accessibility-audit`, `app-store-preflight` |
| Data/AI | `finance`, `context-engineering-kit`, `coding-agent` |
| PM/Стратегия | `pm-skills-digidai`, `pm-skills-phuryn`, `product-manager-skills-deanpeters`, `charlie-cfo`, `linear-skill` |
| Контент | `blog-writer`, `seo-content-writer`, `beautiful-prose`, `humanizer`, `humanize-chinese` |
| Маркетинг | `claude-seo`, `email-marketing-bible`, `aso-skills`, `content-strategy`, `market-research-reports` |
| Медиа | `image-generation`, `image-edit`, `video-generation`, `video-understand`, `youtube-clipper`, `podcast-generate` |
| Соцсети | `postiz-agent`, `tweetclaw`, `x-twitter-scraper`, `x-article-publisher`, `whatsapp-skills` |
| Документы | `docx`, `pdf`, `ppt`, `xlsx`, `frontend-slides`, `nanobanana-ppt` |

**Tier 3 — Meta (улучшают саму систему):**

| Навык | Для чего |
|-------|----------|
| `skill-creator` / `skill-creator-anthropic` | Создание новых навыков с evals |
| `skill-vetter` | Проверка навыков на безопасность |
| `skill-finder-cn` | Поиск навыков на китайских платформах |
| `context-engineering-kit` | Инженерия контекста (14 плагинов) |
| `claude-memory` | Память агента между сессиями |
| `grill-me` | Стресстестирование идей перед реализацией |

---

## Карта навыков по категориям

### Классификация 122 основных навыков; 14 дополнений перечислены в catalog.json

#### 🖥️ КОДИРОВАНИЕ И РАЗРАБОТКА (29)

| Навык | Описание | Роль |
|-------|----------|------|
| `fullstack-dev` | Next.js 16 + TypeScript + Tailwind + shadcn/ui + Prisma | Основной фреймворк |
| `angular-skills` | Angular-разработка | Фронтенд |
| `coding-agent` | AI-assisted кодирование | Генерация кода |
| `context-engineering-kit` | 14 плагинов для инженерии контекста | Мета-кодинг |
| `terraform-skill` | Infrastructure as Code | DevOps |
| `aws-skills` | Amazon Web Services | Облако |
| `redis-skills` | Redis кэширование и хранение | Бэкенд |
| `qdrant-skills` | Векторная БД Qdrant | AI-инфра |
| `rails-upgrade` | Апгрейд Rails приложений | Миграции |
| `ui-skills-ibelick` | UI-компоненты и паттерны | Фронтенд |
| `ui-ux-pro-max` | UX/UI дизайн и прототипы | Дизайн |
| `visual-design-foundations` | Основы визуального дизайна | Дизайн |
| `platform-design-skills` | Дизайн платформ | Архитектура |
| `creative-director` | 571-кейс библиотека креативных решений | Креатив |
| `web-shader-extractor` | Извлечение WebGL/Canvas эффектов | Фронтенд |
| `ios-simulator` | Симулятор iOS | Мобайл |
| `ios-accessibility-audit` | Аудит доступности iOS | QA |
| `app-store-preflight` | Проверка перед App Store | Деплой |
| `ffuf-skill` | Фаззинг и безопасность | Security |
| `kreuzberg` | Berlin-crew разработка | Кодинг |
| `vexor` | Кастомный кодинг | Кодинг |
| `venice-skills` | Venice AI интеграция | AI |
| `wonda` | Wonda AI | AI |
| `dorothy` | Dorothy AI | AI |
| `opc-skills` | OPC-UA протоколы | IoT |
| `multi-search-engine` | Мультипоисковик | Research |
| `auto-target-tracker` | Автономный трекер | Automation |
| `tutor-skills` | Обучение программированию | Education |
| `storyboard-manager` | Управление сторибордами | Design |

#### 🔍 ИССЛЕДОВАНИЕ И АНАЛИЗ (13)

| Навык | Описание | Источник |
|-------|----------|----------|
| `last30days` | Ресерч за 30 дней из 14+ источников | Reddit, HN, X, YouTube, TikTok |
| `web-search` | Веб-поиск через z-ai-web-dev-sdk | z-ai |
| `web-reader` | Извлечение контента из веб-страниц | z-ai |
| `aminer-academic-search` | Академический поиск (AMiner) | AMiner |
| `aminer-daily-paper` | Ежедневные рекомендации статей | AMiner |
| `aminer-free-academic` | Бесплатный академический доступ | AMiner |
| `qingyan-research` | Qingyan исследования | CN |
| `market-research-reports` | Отчёты маркетинговых исследований | Research |
| `notebooklm-skill` | Google NotebookLM запросы | Google |
| `finance` | Финансовые данные и анализ | Markets |
| `stock-analysis-skill` | Анализ акций | Finance |
| `get-fortune-analysis` | Анализ гороскопов/фортуны | Fun |
| `dream-interpreter` | Толкование снов | Fun |

#### ✅ КАЧЕСТВО И БЕЗОПАСНОСТЬ (9)

| Навык | Описание | Этап |
|-------|----------|------|
| `playwright-skill` | Браузерное тестирование | QA |
| `coderabbit-skills` | AI code review | Review |
| `humanizer` | Удаление AI-признаков из текста | Post-processing |
| `humanize-chinese` | Humanize для китайского текста | Post-processing |
| `unslop` | Улучшение качества текста | Post-processing |
| `skill-vetter` | Проверка навыков на безопасность | Security |
| `app-store-preflight` | Проверка перед App Store | Pre-deploy |
| `context-engineering-kit` | 14 плагинов для контекста | Meta-QA |
| `grill-me` | Стресстест идей | Pre-dev |

#### 📋 PM И СТРАТЕГИЯ (8)

| Навык | Описание | Фокус |
|-------|----------|-------|
| `orchestrator-agent` | Мульти-агентная оркестрация | Координация |
| `pm-skills-digidai` | PM навыки (DiGiDai) | Управление продуктами |
| `pm-skills-phuryn` | PM навыки (Phuryn) | Управление продуктами |
| `product-manager-skills-deanpeters` | PM навыки (Dean Peters) | Управление продуктами |
| `charlie-cfo` | Финансовый анализ для стартапов | Финансы |
| `linear-skill` | Управление задачами в Linear | Project mgmt |
| `founder-skills` | Навыки фаундера | Стратегия |
| `interview-designer` | Дизайн интервью | Research |

#### 📝 КОНТЕНТ И ПИСЬМО (9)

| Навык | Описание | Формат |
|-------|----------|--------|
| `beautiful-prose` | Чистый литературный английский | Prose |
| `blog-writer` | Написание блогов | Blog |
| `seo-content-writer` | SEO-оптимизированный контент | Web |
| `claude-speed-reader` | Быстрое чтение документов | Research |
| `translate-book` | Перевод книг | Translation |
| `resume-skills` | Создание резюме | Career |
| `contentanalysis` | Анализ контента | Analytics |
| `anti-pua` | Контент против манипуляций | Writing |
| `gift-evaluator` | Оценка подарков | Fun |

#### 📊 ДОКУМЕНТЫ И ВИЗУАЛИЗАЦИЯ (8)

| Навык | Описание | Формат |
|-------|----------|--------|
| `docx` | Создание/редактирование Word документов | .docx |
| `pdf` | Создание/редактирование PDF | .pdf |
| `ppt` | Создание/редактирование PowerPoint | .pptx |
| `frontend-slides` | HTML-презентации с анимациями | HTML |
| `nanobanana-ppt` | Альтернативные презентации | .pptx |
| `xlsx` | Электронные таблицы | .xlsx |
| `charts` | Графики и диаграммы | PNG/SVG |
| `hand-drawn-diagrams` | Рукописные диаграммы (Excalidraw) | SVG |

#### 📱 МАРКЕТИНГ И КОММУНИКАЦИЯ (15)

| Навык | Описание | Канал |
|-------|----------|-------|
| `claude-seo` | SEO-оптимизация (25 поднавыков) | Web |
| `email-marketing-bible` | Email-маркетинг (908 источников, 4798 инсайтов) | Email |
| `aso-skills` | App Store Optimization (30+ стратегий) | App Stores |
| `content-strategy` | Контент-стратегия | Content |
| `marketing-mode` | Маркетинговый режим | General |
| `marketing-skills-coreyhaines` | Маркетинг (Corey Haines) | General |
| `postiz-agent` | Публикация в 28+ каналов | Multi-channel |
| `tweetclaw` | X/Twitter контент | X |
| `x-twitter-scraper` | Парсинг X/Twitter | X |
| `x-article-publisher` | Публикация статей в X | X |
| `whatsapp-skills` | WhatsApp интеграция | WhatsApp |
| `courier-skills` | Уведомления (email, SMS, push, Slack) | Multi-channel |
| `resend-skills` | Email через Resend | Email |
| `ai-marketing-skills-brian` | AI-маркетинг (Brian) | General |
| `advertising-skills-kimbarrett` | Реклама (Kim Barrett) | Ads |

#### 🎨 МЕДИА И ГЕНЕРАЦИЯ (11)

| Навык | Описание | Тип |
|-------|----------|-----|
| `image-generation` | Генерация изображений | Image |
| `image-edit` | Редактирование изображений | Image |
| `image-understand` | Понимание изображений (VLM) | Vision |
| `video-generation` | Генерация видео | Video |
| `video-understand` | Анализ видео | Video |
| `youtube-clipper` | Клипы из YouTube видео | Video |
| `podcast-generate` | Генерация подкастов | Audio |
| `ASR` | Speech-to-text | Audio |
| `TTS` | Text-to-speech | Audio |
| `VLM` | Vision-Language Model | Vision |
| `LLM` | Chat completions | Text |

#### 🔧 META-НАВЫКИ И ИНФРАСТРУКТУРА (16)

| Навык | Описание | Назначение |
|-------|----------|------------|
| `superpowers` | 14 поднавыков разработки | Методология |
| `superpowers-lab` | Лаборатория Superpowers | Эксперименты |
| `spec-kit` | Spec-Driven Development | Методология |
| `skill-creator` | Создание навыков | Meta |
| `skill-creator-anthropic` | Создание навыков (Anthropic) | Meta |
| `handoff` | Передача контекста между сессиями | Инфра |
| `claude-memory` | Память агента | Инфра |
| `writing-plans` | Планирование | Методология |
| `agent-browser` | Автоматизация браузера | QA/Research |
| `obsidian-skills` | Obsidian vault интеграция | Знания |
| `skill-finder-cn` | Поиск навыков (CN) | Meta |
| `nutrient-agent-skill` | Агент по питанию | Domain |
| `mindfulness-meditation` | Медитация | Wellness |
| `openaccountants` | Бухгалтерия | Finance |
| `ai-news-collectors` | Сбор AI-новостей | Research |
| `ai-skills-sanjay` | Коллекция AI-навыков (Sanjay) | Meta |

---

## Мастер-воркфлоу разработки

### Фаза 0: Инициализация (один раз на проект)

```
1. Создать CLAUDE.md в корне проекта
   ├── Описание проекта и цели
   ├── Tech stack и архитектура
   ├── Конвенции кодирования
   ├── Структура директорий
   └── Ссылки на ключевые файлы

2. Настроить AGENTS.md
   ├── Список доступных навыков
   ├── Кросс-ссылки между навыками
   └── Мастер-воркфлоу

3. Инициализировать HANDOFF.md
   ├── Цель проекта
   ├── Текущий прогресс
   └── Следующие шаги

4. Запустить playwright-skill setup
   $ cd skills/playwright-skill && npm run setup
```

### Фаза 1: Исследование и планирование

```
GATHER (orchestrator-agent)
  │
  ├── grill-me ──── Стресстест идеи (3-5 минут)
  │   "Проверь идею на прочность: аудитория, MVP, риски"
  │
  ├── last30days ─── Ресерч рынка и трендов (10-15 минут)
  │   "Что происходит в domain X за последние 30 дней"
  │
  ├── web-search ─── Поиск конкурентов и решений (5 минут)
  │   "Найди аналоги X на рынке"
  │
  └── pm-skills ──── PM-анализ: пользователя, боли, метрики (10 минут)
      "Определи целевую аудиторию и ключевые метрики"
```

### Фаза 2: Спецификация

```
DECOMPOSE (orchestrator-agent + spec-kit)
  │
  ├── spec-kit ──── Executable spec из требований
  │   /speckit.constitution → /speckit.specify → /speckit.clarify
  │
  ├── writing-plans ──── Детальный план реализации
  │   Задачи по 2-5 минут, чекпоинты, зависимости
  │
  └── DEBATE (orchestrator-agent) ──── Обсуждение подходов
      Два подхода → сравнение → выбор лучшего
```

### Фаза 3: Реализация

```
DELEGATE + EXECUTE (orchestrator-agent + superpowers)
  │
  ├── fullstack-dev ──── Основная разработка (Next.js)
  │   TDD → код → проверка
  │
  ├── angular-skills ──── Если Angular-проект
  │
  ├── Бэкенд ──── redis/aws/terraform по потребности
  │
  └── UI/UX ──── ui-skills / ui-ux-pro-max / visual-design-foundations
```

### Фаза 4: Качество

```
REFLECT + VERIFY (orchestrator-agent + quality skills)
  │
  ├── playwright-skill ──── Браузерное тестирование
  │   Десктоп + мобайл + формы + навигация
  │
  ├── coderabbit-skills ──── Code review
  │   Security + performance + test coverage
  │
  ├── humanizer / humanize-chinese ──── Если есть текст
  │   Удаление AI-признаков
  │
  ├── skill-vetter ──── Если создавались навыки
  │   Проверка на безопасность
  │
  └── app-store-preflight ──── Если мобильное приложение
      Проверка перед App Store
```

### Фаза 5: Синтез и доставка

```
SYNTHESIZE + DELIVER (orchestrator-agent)
  │
  ├── docx/pdf/xlsx ──── Если нужны документы
  │
  ├── ppt/frontend-slides ──── Если нужна презентация
  │
  ├── charts ──── Если нужна визуализация
  │
  └── handoff ──── Обновление контекста для следующей сессии
```

---

## Quality Gates

### Gate 1: Pre-Development (до кода)

- [ ] Для неоднозначной/высокорисковой задачи применён `grill-lite`; иначе причина пропуска зафиксирована
- [ ] Рынок исследован через `last30days` / `web-search`
- [ ] Спецификация создана через `spec-kit`, если изменение нетривиальное
- [ ] План написан через `writing-plans`, если работа требует декомпозиции
- [ ] Архитектурные решения обсуждены через `orchestrator-agent/DEBATE`

### Gate 2: Pre-Commit (до коммита)

- [ ] Код соответствует спецификации (`spec-kit`)
- [ ] Self-Refine пройден минимум 1 цикл (`orchestrator-agent/REFLECT`)
- [ ] Форматирование и линтинг пройдены
- [ ] Типы проверены (TypeScript)

### Gate 3: Pre-Merge (до мержа)

- [ ] Code review пройден (`coderabbit-skills`)
- [ ] Браузерные тесты пройдены (`playwright-skill`), если изменён UI/web-путь
- [ ] Все тесты зелёные
- [ ] Нет конфликтов между агентами

### Gate 4: Pre-Deploy (до деплоя)

- [ ] Безопасность проверена (`skill-vetter` / `ffuf-skill`)
- [ ] App Store проверка (`app-store-preflight`) — если мобильное
- [ ] Accessibility аудит (`ios-accessibility-audit`) — если мобильное
- [ ] Terraform plan reviewed — если инфраструктура

### Gate 5: Post-Delivery (после доставки)

- [ ] `handoff` обновлён
- [ ] `claude-memory` сохранена ключевая информация
- [ ] Документация актуальна
- [ ] AGENTS.md актуален

---

## Оркестрация: какой навык — когда

### Матрица принятия решений

```
Что нужно сделать?
│
├── Новая задача/идея
│   ├── Нужна проверка идеи? → grill-me
│   ├── Нужен ресерч? → last30days + web-search
│   └── Нужен план? → writing-plans + spec-kit
│
├── Писать код
│   ├── Next.js приложение? → fullstack-dev
│   ├── Angular приложение? → angular-skills
│   ├── Python? → coding-agent
│   ├── Инфраструктура? → terraform + aws + redis
│   └── Мобильное? → ios-simulator + ui-skills
│
├── Проверять качество
│   ├── UI в браузере? → playwright-skill
│   ├── Код на review? → coderabbit-skills
│   ├── Безопасность? → skill-vetter + ffuf-skill
│   ├── App Store? → app-store-preflight
│   └── AI-текст? → humanizer + humanize-chinese
│
├── Создавать документы
│   ├── Word? → docx
│   ├── PDF? → pdf
│   ├── Презентация? → ppt или frontend-slides
│   ├── Таблица? → xlsx
│   ├── График? → charts
│   └── Диаграмма? → hand-drawn-diagrams
│
├── Маркетинг и контент
│   ├── SEO? → claude-seo
│   ├── Email? → email-marketing-bible + resend-skills
│   ├── Соцсети? → postiz-agent + tweetclaw
│   ├── Блог? → blog-writer + seo-content-writer
│   └── App Store? → aso-skills
│
├── Медиа
│   ├── Картинки? → image-generation + image-edit
│   ├── Видео? → video-generation + youtube-clipper
│   ├── Аудио/подкаст? → podcast-generate
│   ├── Транскрипция? → ASR
│   └── Анализ медиа? → image-understand + video-understand
│
├── Управление проектом
│   ├── Задачи? → linear-skill
│   ├── PM-анализ? → pm-skills-digidai + pm-skills-phuryn
│   ├── Финансы? → charlie-cfo
│   └── Контекст между сессиями? → handoff + claude-memory
│
└── Meta/улучшение системы
    ├── Создать навык? → skill-creator + skill-creator-anthropic
    ├── Проверить навык? → skill-vetter
    ├── Найти навык? → skill-finder-cn
    └── Улучшить контекст? → context-engineering-kit
```

---

## Пайплайны по типам задач

### Пайплайн 1: Full-Stack Web Application

```
1. grill-me → проверка идеи
2. last30days + web-search → ресерч конкурентов
3. spec-kit → executable spec
4. writing-plans → детальный план
5. fullstack-dev → реализация (TDD)
6. playwright-skill → браузерное тестирование
7. coderabbit-skills → code review
8. charts → визуализация метрик (если нужно)
9. handoff → обновление контекста
```

### Пайплайн 2: SaaS Product Launch

```
1. grill-me → проверка бизнес-модели
2. charlie-cfo → финансовый анализ (unit economics, runway)
3. pm-skills → PM-анализ (пользователи, боли, метрики)
4. last30days → тренды рынка
5. spec-kit + writing-plans → спецификация и план
6. fullstack-dev → разработка
7. playwright-skill → QA
8. claude-seo + aso-skills → оптимизация
9. email-marketing-bible → email-кампания
10. postiz-agent → мульти-канал публикация
11. handoff → контекст
```

### Пайплайн 3: Контент-маркетинг кампания

```
1. market-research-reports → анализ рынка
2. content-strategy → контент-стратегия
3. blog-writer + seo-content-writer → статьи
4. beautiful-prose / humanizer → полировка текста
5. image-generation → визуалы
6. charts → инфографика
7. ppt / frontend-slides → презентация
8. postiz-agent → публикация в 28+ каналов
9. email-marketing-bible → email-рассылка
10. claude-seo → SEO-мониторинг
```

### Пайплайн 4: Mobile App (iOS)

```
1. grill-me → проверка идеи
2. pm-skills → PM-анализ
3. spec-kit + writing-plans → spec и план
4. ui-ux-pro-max + visual-design-foundations → дизайн
5. fullstack-dev → бэкенд + API
6. ios-simulator → тестирование на симуляторе
7. playwright-skill → веб-версия (если есть)
8. ios-accessibility-audit → аудит доступности
9. app-store-preflight → проверка перед App Store
10. aso-skills → оптимизация в App Store
11. handoff → контекст
```

### Пайплайн 5: AI/ML Project

```
1. grill-me → проверка идеи
2. aminer-academic-search → поиск исследований
3. last30days → тренды AI
4. spec-kit + writing-plans → spec и план
5. context-engineering-kit → инженерия промптов
6. coding-agent → реализация
7. playwright-skill → тестирование
8. coderabbit-skills → review
9. skill-vetter → проверка безопасности промптов
10. handoff → контекст
```

### Пайплайн 6: Научная статья / Отчёт

```
1. aminer-academic-search → поиск источников
2. aminer-daily-paper → рекомендации статей
3. web-reader → извлечение контента из URL
4. notebooklm-skill → запросы к NotebookLM
5. docx / pdf → создание документа
6. charts → графики и визуализации
7. beautiful-prose / humanize-chinese → полировка
8. xlsx → таблицы с данными
9. ppt / frontend-slides → презентация
```

### Пайплайн 7: Создание нового навыка

```
1. skill-vetter → проверить безопасность идеи
2. skill-creator-anthropic → захват интента → интервью → SKILL.md
3. context-engineering-kit → инженерия контекста
4. coderabbit-skills → review SKILL.md
5. skill-creator-anthropic → evals → бенчмарки
6. skill-vetter → финальная проверка безопасности
7. AGENTS.md → обновление каталога
```

---

## Конфигурация среды

### Минимальная настройка (обязательно)

```bash
# 1. Установка playwright (для тестирования)
cd skills/playwright-skill && npm run setup

# 2. Создать HANDOFF.md в корне проекта
# (агент сделает это автоматически через навык handoff)

# 3. Добавить AGENTS.md в корень проекта
# (уже есть в репозитории)
```

### Рекомендуемая настройка (для команды)

```
project-root/
├── AGENTS.md              ← Кatalog навыков (этот репозиторий)
├── CLAUDE.md              ← Конвенции проекта (создать)
├── HANDOFF.md             ← Контекст между сессиями (auto)
├── DEVELOPMENT.md         ← Этот файл (мастер-логика)
├── WORKFLOWS.md           ← Сценарии использования
├── .claude/
│   ├── commands/          ← Кастомные slash-команды
│   ├── agents/            ← Специализированные агенты
│   └── hooks/             ← Автоматические quality gates
├── skills/                ← Навыки (этот репозиторий)
│   ├── orchestrator-agent/
│   ├── superpowers/
│   ├── spec-kit/
│   └── ... (120+ навыков)
└── src/                   ← Код проекта
```

### Модель за задачу (routing)

| Тип задачи | Рекомендуемая модель | Почему |
|-----------|---------------------|--------|
| Архитектура, декомпозиция | Max (Opus 4.7 / o3) | Сложное рассуждение |
| PM-анализ, стратегия | Max (Opus 4.7) | Глубокий анализ |
| Генерация кода | Mid (Sonnet 4.6 / o4-mini) | Оптимальное соотношение |
| Code review | Max (Opus 4.7) | Критическое мышление |
| Форматирование, linting | Fast (Haiku / Flash) | Простые задачи |
| SEO-текст, маркетинг | Mid (Sonnet) | Баланс качества и скорости |
| Тестирование | Mid (Sonnet) | Структурированный подход |

---

## Антипаттерны и запреты

### 10 запретов для агентской разработки

1. **Не пропускай фазы воркфлоу**. GATHER → DECOMPOSE → DEBATE → DELEGATE → EXECUTE → REFLECT → SYNTHESIZE → VERIFY → DELIVER. Каждая фаза существует не просто так.

2. **Не начинай крупную фичу без спецификации**. Для нетривиальных изменений используй `spec-kit` + `writing-plans`; read-only, перевод и маленькие локальные правки не требуют полного SDD-пайплайна.

3. **Не коммить без тестов**. `playwright-skill` для UI, unit tests для логики. Голый код в прод — нет.

4. **Не используй "think step by step"**. Reasoning models 2026 делают это нативно. Дополнительные CoT-инструкции = шум.

5. **Не доверяй AI-тексту без проверки**. `humanizer` / `humanize-chinese` — обязательны для любого текста, который видят люди.

6. **Не запускай агентов без quality gates**. Каждый артефакт проходит: Self-Refine → Code Review → Тесты. Без исключений.

7. **Не теряй контекст между сессиями**. `handoff` + `claude-memory` — обязательны. Новая сессия = новое задание без HANDOFF.md.

8. **Используй grilling по риску**. `grill-lite` полезен при неоднозначной фиче, архитектуре или выборе зависимости; для тривиальных задач и явного «просто сделай» пропускай интервью.

9. **Не используй агрессивные промпты**. "CRITICAL!", "YOU MUST", "NEVER" — снижают качество у Claude. Прямолинейность через clarity, не через капслок.

10. **Не превышай бюджет без чекпоинта**. `orchestrator-agent` — hard stop 95%, alert 80%. Сохраняй прогресс через `/save`.

---

## Чеклист готовности проекта

### Перед началом разработки

- [ ] `AGENTS.md` создан и актуален
- [ ] `CLAUDE.md` создан с конвенциями проекта
- [ ] `HANDOFF.md` инициализирован
- [ ] `playwright-skill` установлен (`npm run setup`)
- [ ] Tier 1 навыки изучены и поняты
- [ ] Пайплайн для типа задачи выбран из [Пайплайны](#пайплайны-по-типам-задач)

### Перед коммитом

- [ ] Спецификация существует (`spec-kit`)
- [ ] Self-Refine пройден (минимум 1 цикл)
- [ ] Code review пройден (`coderabbit-skills`)
- [ ] Браузерные тесты пройдены (`playwright-skill`)
- [ ] Форматирование и линтинг пройдены

### Перед деплоем

- [ ] Все Quality Gates пройдены (см. [Quality Gates](#quality-gates))
- [ ] `handoff` обновлён
- [ ] Документация актуальна
- [ ] Безопасность проверена (`skill-vetter`)
