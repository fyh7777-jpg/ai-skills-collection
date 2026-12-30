# AGENTS.md — Навыки AI-агента

Каталог навыков для AI-агентов. Исходники навыков находятся в `skills/` внутри репозитория; место установки выбирается отдельно для каждого хоста через `skills` CLI.

**Всего навыков: 136** | **Категорий: 10** | **Файлов: 20 288 tracked blobs**

---

## Документация проекта

| Файл | Назначение |
|------|-----------|
| **[DEVELOPMENT.md](./DEVELOPMENT.md)** | Мастер-логика: архитектура, quality gates, пайплайны, антипаттерны |
| **[WORKFLOWS.md](./WORKFLOWS.md)** | 10 готовых сценариев: копируй промпт → вставь → получи результат |
| **[AGENTS.md](./AGENTS.md)** | Этот файл: каталог навыков с описаниями и примерами |

---

## Быстрый старт

```
1. Прочитай DEVELOPMENT.md — пойми систему
2. Выбери сценарий из WORKFLOWS.md — под свою задачу
3. Обратись к навыку по имени: "Используй grill-me"
```

---

## Ключевые навыки (Tier 1 — Core)

Это ядро доступных инструментов. Выбирай только нужные навыки по типу и риску задачи; не загружай весь набор автоматически.

| Навык | Роль | Когда |
|-------|------|-------|
| `orchestrator-agent` | Координатор | Сложные задачи, мульти-агентная работа |
| `superpowers` | Методология | Планирование, TDD, code review, debugging |
| `spec-kit` | Спецификации | Spec-Driven Development |
| `writing-plans` | Планирование | Детальные планы с задачами |
| `handoff` | Персистентность | Контекст между сессиями |
| `playwright-skill` | QA | Браузерное тестирование |
| `coderabbit-skills` | Review | Автоматический code review |
| `grill-me` | Валидация | Стресстест идей |
| `grill-lite` | Выравнивание + минимальный код | Быстрый цикл: вопросы раундами → мини-спека → минимальный дифф |

Подробно про 136 индексированных навыков (122 основных в ручной классификации + 14 дополнений в catalog.json) — в [DEVELOPMENT.md](./DEVELOPMENT.md#карта-навыков-по-категориям).

---

## Навыки-ядро (подробно)

### 1. grill-me

**Путь:** `skills/grill-me/`
**Источник:** [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/productivity/grill-me)
**Лицензия:** MIT
**Файлов:** 1 (SKILL.md)

**Назначение:** Прожарка проекта или идеи до начала разработки. Агент задаёт вопросы по каждому аспекту плана, проходя по всем веткам дерева решений, пока не будет достигнуто общее понимание. Вопросы задаются по одному, на каждый предлагается рекомендуемый ответ. Если вопрос можно разрешить, изучив кодовую базу, агент изучает её вместо вопроса.

**Триггер:** Пользователь хочет проверить план на прочность, стресстестировать дизайн, или говорит "grill me".

**Пример использования:**
```
Используй grill-me.
Идея: генератор AI-фотосессий по фото.
Проверь аудиторию, загрузку, стиль, результат, оплату, ограничения и критерии готовности. Пока бриф сырой, код не пиши.
```

---

### 1a. grill-lite

**Путь:** `skills/grill-lite/`
**Источник:** объединённая адаптация: mattpocock/skills (grilling) + DietrichGebert/ponytail + гейт «спека до кода» (superpowers)
**Лицензия:** MIT
**Файлов:** 1 (SKILL.md)

**Назначение:** Один скилл на весь цикл: Фаза 1 — grilling-lite (раунды до 5 вопросов с рекомендуемыми ответами, бюджет 2 раунда, мини-спека с критериями приёмки, код только после «да»); Фаза 2 — ponytail (лестница переиспользования, минимальный полный дифф, запрет резать валидацию/безопасность, тест на нетривиальную логику). Сдача — блоком «Сделано / Проверки / Не проверено и риски».

**Триггер:** «grill-lite», «уточни задачу», «проверь план», «минимальный код», «без лишнего кода», любая нетривиальная правка.

**Пример использования:**
```
Используй grill-lite.
Задача: отчёт по загрузке мастеров за месяц.
Сначала вопросы раундами, потом мини-спека, код только после моего «да».
```

---

### 2. superpowers

**Путь:** `skills/superpowers/`
**Источник:** [obra/superpowers](https://github.com/obra/superpowers)
**Лицензия:** MIT
**Файлов:** 41

**Назначение:** Полная методология разработки ПО для кодирующих агентов. Держит агента в узде: сначала документация и план, потом правки, в конце проверка. Включает 14 специализированных навыков:

| Навык | Описание |
|-------|----------|
| `using-superpowers` | Бутстрап навыков (загружается при старте сессии) |
| `brainstorming` | Сократовское уточнение дизайна через вопросы |
| `writing-plans` | Детальные планы реализации с задачами по 2-5 минут |
| `executing-plans` | Пакетное выполнение с чекпоинтами |
| `subagent-driven-development` | Двухэтапный ревью (соответствие спеку + качество кода) |
| `dispatching-parallel-agents` | Параллельные воркфлоу через сабагентов |
| `test-driven-development` | RED-GREEN-REFACTOR цикл |
| `systematic-debugging` | 4-фазный процесс поиска корневой причины |
| `requesting-code-review` | Чеклист перед ревью |
| `receiving-code-review` | Работа с фидбеком |
| `using-git-worktrees` | Параллельные ветки разработки |
| `finishing-a-development-branch` | Воркфлоу мержа/PR |
| `verification-before-completion` | Проверка, что исправление действительно работает |
| `writing-skills` | Создание новых навыков по best practices |

**Базовый воркфлоу:** brainstorming → git-worktree → writing-plans → subagent-driven-development → TDD → code-review → finishing-branch.

**Пример использования:**
```
Используй superpowers.
Составь план разработки и проверки.
После реализации проверь страницу. Соседние файлы не трогай.
```

---

### 3. skill-creator (Anthropic)

**Путь:** `skills/skill-creator-anthropic/`
**Источник:** [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/skill-creator)
**Лицензия:** Apache 2.0
**Файлов:** 21

**Назначение:** Упаковывает повторяемые действия в навыки. Полный цикл создания: захват интента → интервью → написание SKILL.md → тест-кейсы → запуск на сабагентах → оценка результатов → итеративное улучшение → оптимизация описания для триггеринга. Включает инструменты для бенчмаркинга, оценки (grader, analyzer, comparator) и визуализации результатов.

**Ключевые компоненты:**
- `SKILL.md` — основная инструкция навыка (~32K символов)
- `agents/` — промпты для специализированных сабагентов (анализатор, градер, компаратор)
- `scripts/` — Python-утилиты (агрегация бенчмарков, запуск evals, улучшение описания, упаковка)
- `eval-viewer/` — HTML-просмотрщик результатов тестирования
- `references/schemas.md` — JSON-схемы для конфигурации evals

**Триггер:** Создание нового навыка с нуля, редактирование существующего, запуск оценок, оптимизация описания.

**Пример использования:**
```
Используй skill-creator.
Оформи workflow AI-фотосессий как skill: триггеры, входные данные, шаги, ошибки, проверка.
```

---

### 4. last30days

**Путь:** `skills/last30days/`
**Источник:** [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill)
**Лицензия:** MIT
**Версия:** 3.2.1
**Файлов:** 94

**Назначение:** AI-агент как многоисточниковая поисковая система. Собирает свежий ресерч по заданной теме за 30 дней из: Reddit, X/Twitter, YouTube, TikTok, Hacker News, Polymarket, GitHub, Bluesky, Threads, Pinterest, Perplexity, Digg и веба. Результаты ранжируются по апвоутам, лайкам и реальным деньгам (Polymarket), а не по решению редакторов.

**Типы запросов:**
- `GENERAL` — общее понимание темы
- `RECOMMENDATIONS` — список конкретных вещей ("лучшие X")
- `NEWS` — текущие события
- `COMPARISON` — сравнение ("X vs Y")
- `PROMPTING` — промпты и best practices

**Ключевые файлы:**
- `SKILL.md` — контракт навыка (~1668 строк, 128KB)
- `scripts/last30days.py` — основной движок ресерча
- `CLAUDE.md` — инструкции для Claude
- `lib/` — 56 модулей Python (Reddit, HN, YouTube, TikTok, Bluesky и др.)
- `scripts/briefing.py`, `scripts/watchlist.py` — утилиты для брифингов

**Зависимости (опционально):** Python 3.12+, API-ключи для расширенных источников (SCRAPECREATORS_API_KEY, AUTH_TOKEN/CT0 для X, BSKY_HANDLE/BSKY_APP_PASSWORD для Bluesky и др.).

**Пример использования:**
```
Используй last30days.
Тема: AI-сервисы для студийных фотосессий по фото.
Дай выжимку со ссылками: релизы, споры, GitHub, продукты.
```

---

### 5. handoff

**Путь:** `skills/handoff/`
**Источник:** [ykdojo/claude-code-tips](https://github.com/ykdojo/claude-code-tips/tree/main/skills/handoff)
**Лицензия:** MIT
**Файлов:** 1 (SKILL.md)

**Назначение:** Переносит ключевые знания между сессиями. Создаёт или обновляет файл HANDOFF.md в корне проекта, содержащий:

- **Goal** — что мы пытаемся сделать
- **Current Progress** — что уже сделано
- **What Worked** — подходы, которые сработали
- **What Didn't Work** — подходы, которые не сработали (чтобы не повторять)
- **Next Steps** — чёткие действия для продолжения

Новый агент может продолжить работу без пересказа переписки — достаточно указать путь к HANDOFF.md.

**Пример использования:**
```
Используй handoff.
Обнови HANDOFF.md: цель, прогресс, решения, проблемы, вопросы, следующие шаги. Новый агент должен продолжить без пересказа переписки.
```

---

### 6. playwright-skill

**Путь:** `skills/playwright-skill/`
**Источник:** [lackeyjb/playwright-skill](https://github.com/lackeyjb/playwright-skill)
**Лицензия:** MIT
**Файлов:** 10

**Назначение:** Гоняет проект в браузере через Playwright. Автоматически обнаруживает запущенные dev-серверы, пишет кастомные скрипты в /tmp, тестирует страницы, кликает кнопки, проверяет формы и мобильную версию. Ловит баги, которые не видны в коде.

**Ключевые возможности:**
- Автообнаружение dev-серверов на localhost
- Тестирование нескольких viewport (desktop 1920x1080, tablet 768x1024, mobile 375x667)
- Заполнение и отправка форм
- Проверка логина и редиректов
- Поиск битых ссылок
- Скриншоты для отладки
- Обработка cookie-баннеров
- Настраиваемые HTTP-заголовки

**Ключевые файлы:**
- `SKILL.md` — основная инструкция
- `run.js` — универсальный исполнитель Playwright
- `lib/helpers.js` — утилиты (detectDevServers, safeClick, safeType, handleCookieBanner)
- `API_REFERENCE.md` — полная документация API Playwright

**Установка (один раз):** `cd skills/playwright-skill && npm run setup`

**Пример использования:**
```
Используй playwright-skill.
Открой локальные страницы проекта.
Проверь десктоп и мобильную версию: загрузка фото, выбор стиля, форма. Если есть проблемы, исправь и проверь снова.
```

---

### 7. obsidian-skills

**Путь:** `skills/obsidian-skills/`
**Источник:** [kepano/obsidian-skills](https://github.com/kepano/obsidian-skills)
**Лицензия:** MIT
**Версия:** 1.0.1
**Файлов:** 14

**Назначение:** Кладёт рабочие материалы в Obsidian vault: бриф, ссылки, решения, статус, следующий шаг. Контекст остаётся в заметках, а не теряется в переписке. Включает 5 поднавыков:

| Поднавык | Описание |
|----------|----------|
| `obsidian-markdown` | Создание/редактирование `.md` файлов с Obsidian-синтаксисом (wikilinks, callouts, embeds, properties, tags) |
| `obsidian-bases` | Создание/редактирование `.base` файлов с views, filters, formulas и summaries |
| `json-canvas` | Создание/редактирование `.canvas` файлов с nodes, edges, groups и connections |
| `obsidian-cli` | Взаимодействие с vault через CLI (поиск, задачи, разработка плагинов) |
| `defuddle` | Извлечение чистого markdown из веб-страниц, удаление мусора для экономии токенов |

**Референсы:** callouts (note, tip, warning и др.), embeds (заметки, изображения, аудио, PDF), properties (frontmatter), примеры canvas (mind maps, project boards, flowcharts).

**Пример использования:**
```
Используй obsidian-skills.
Создай заметку в vault: бриф, ссылки, решения, статус, шаги. Свяжи её с темой AI-фотосессий.
```

---

### 8. spec-kit

**Путь:** `skills/spec-kit/`
**Источник:** [github/spec-kit](https://github.com/github/spec-kit)
**Лицензия:** MIT
**Файлов:** ~190

**Назначение:** Официальный инструмент GitHub для Spec-Driven Development (SDD). Делает спецификации исполняемыми — из спецификаций напрямую генерируются рабочие реализации, а не просто руководство. Переворачивает традиционный подход: спецификации — король, код выводится из них.

**Ключевые компоненты:**
- **Specify CLI** (`specify`) — Python CLI для управления spec-driven проектами
- **9 slash-команд:** `/speckit.constitution`, `/speckit.specify`, `/speckit.clarify`, `/speckit.plan`, `/speckit.tasks`, `/speckit.implement`, `/speckit.analyze`, `/speckit.checklist`, `/speckit.taskstoissues`
- **30+ интеграций** с AI-агентами: Claude, Copilot, Gemini, Cursor, Codex, Windsurf, Devin и др.
- **Система расширений** — добавление новых команд/воркфлоу (например, git-интеграция)
- **Система пресетов** — кастомизация шаблонов/терминологии
- **Workflow-движок** — YAML-автоматизация с fan-out/fan-in, gates, loops

**Структура:**
| Каталог | Содержимое |
|---------|------------|
| `src/specify_cli/` | Python-код CLI (35 файлов), интеграции (30+), воркфлоу |
| `templates/` | Шаблоны SDD (конституция, спецификация, план, задачи, чеклист) |
| `extensions/` | Система расширений + git-расширение |
| `presets/` | Система пресетов |
| `workflows/` | Workflow-движок |
| `tests/` | Тест-сьют (45 файлов) |
| `docs/` | Документация |

**Пример использования:**
```
Используй spec-kit.
/specify — загрузи конституцию проекта, напиши спецификацию для модуля AI-фотосессий.
```

---

### 9. agency-agents

**Путь:** `skills/agency-agents/`
**Источник:** [msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents)
**Лицензия:** MIT
**Файлов:** ~238

**Назначение:** Коллекция из **200+ AI-агентов-специалистов** с уникальными персоналиями, организованных по дивизионам. Каждый агент — это markdown-файл (системный промпт), задающий AI специализированную «персону» с идентичностью, миссией, воркфлоу и метриками успеха.

**Дивизионы (14 шт.):**

| Дивизион | Агентов | Примеры |
|----------|---------|--------|
| `academic/` | 5 | Anthropologist, Historian, Psychologist |
| `design/` | 8 | UI Designer, UX Researcher, Brand Guardian |
| `engineering/` | 28 | Frontend Dev, Backend Architect, AI Engineer, Security |
| `finance/` | 5 | Bookkeeper, Financial Analyst, FP&A, Investment Researcher |
| `game-development/` | 20 | Unity, Unreal, Godot, Roblox, Blender специалисты |
| `marketing/` | 31 | SEO, TikTok, WeChat, Reddit, Growth Hacker |
| `paid-media/` | 7 | PPC, Ad Creative, Programmatic |
| `product/` | 5 | PM, Sprint Prioritizer, Feedback Synthesizer |
| `project-management/` | 6 | Studio Producer, Project Shepherd |
| `sales/` | 8 | Outbound Strategist, Deal Strategist, Sales Coach |
| `spatial-computing/` | 6 | XR, visionOS, Metal |
| `specialized/` | 38 | Blockchain, Healthcare, Legal, Salesforce |
| `strategy/` | — | Playbooks (6 фаз: Discovery → Operate), Runbooks |
| `support/` | 6 | Analytics, Finance, Legal |
| `testing/` | 8 | Accessibility, API, Performance |

**Дополнительно:**
- `integrations/` — 13 готовых интеграций с инструментами (Claude Code, Cursor, Copilot, Gemini и др.)
- `strategy/playbooks/` — 6 фаз стратегического playbook'а (Discovery, Define, Design, Develop, Deploy, Operate)
- `strategy/runbooks/` — 4 сценарных ранбука
- `scripts/` — установка, конвертация, линтинг, i18n

**Пример использования:**
```
Используй agency-agents.
Загрузи агентов: Frontend Dev, UX Researcher, PM.
Создай команду для разработки AI-фотосессий.
```

---

### 10. orchestrator-agent

**Путь:** `skills/orchestrator-agent/`
**Источник:** Авторская разработка (синтез лучших практик 2025–2026)
**Лицензия:** MIT
**Файлов:** 8
**Версия:** FINAL (v2026.04.29 + enhancements)

**Назначение:** Production-ready мульти-агентная система оркестрации. ORCHESTRATOR не выполняет задачи сам — он декомпозирует, назначает специализированных агентов, верифицирует результаты и гарантирует качество. Реализует 9-фазный workflow с 7 ролями, quality gates, системой памяти и адаптивным роутингом моделей.

**Ключевые компоненты:**

| Компонент | Описание |
|-----------|----------|
| `prompts/SYSTEM_PROMPT_FINAL.md` | Полный системный промпт (1550+ строк, 16 секций) |
| `prompts/SYSTEM_PROMPT_v2026.04.29.md` | Исходная версия промпта (базовая) |
| `python/agent_architecture_skeleton.py` | Framework-agnostic Python-скелет (783 строки) |
| `frameworks/openai_agents_sdk.py` | Адаптация для OpenAI Agents SDK |
| `frameworks/crewai.py` | Адаптация для CrewAI |
| `frameworks/langgraph.py` | Адаптация для LangGraph |
| `docs/diff_v2026.04.29_to_FINAL.txt` | Changelog изменений между версиями |
| `SKILL.md` | Описание навыка, архитектура, команды |

**7 ролей агентов:**

| Роль | Задача | Модель |
|------|--------|--------|
| ORCHESTRATOR | Декомпозиция, планирование, синтез, контроль | Max (Opus 4.7 / o3 / Gemini 2.5 Pro) |
| PLANNER | Декомпозиция на атомарные шаги, граф зависимостей | Max |
| SPECIALIST | Выполнение атомарных задач в изоляции | По routing |
| RESEARCHER | Поиск фактов, сбор данных, provenance | Mid (Sonnet / o4-mini) |
| CRITIC/VERIFIER | Аудит по 5 измерениям: factual, logical, complete, format, consistency | Max |
| META_CRITIC | Reverse Prompting: reconstruct → gap analysis → optimize | Max |
| OPTIMIZER | Self-play: генерация альтернативы, сравнение, синтез | Max |

**9 фаз workflow:**
```
GATHER → DECOMPOSE → DEBATE → DELEGATE → EXECUTE → REFLECT → SYNTHESIZE → VERIFY → DELIVER
```

**Протоколы качества:**
- **SELF_REFINE**: Generate → Critique → Refine (max 3 итерации)
- **REVERSE_PROMPTING**: META_CRITIC реконструирует промпт из output, оптимизирует, перегенерирует
- **QUALITY_GATES**: PRE/POST чеклисты. PASS(≥90)/PARTIAL(75-89)/FAIL(<75)
- **Система памяти**: TASK_MEMORY, STRATEGY_MEMORY, USER_MEMORY, ERROR_MEMORY

**Пример использования (как системный промпт):**
```
Загрузи skills/orchestrator-agent/prompts/SYSTEM_PROMPT_FINAL.md как system prompt.
/start — начни с GATHER, задай уточняющие вопросы.
```

**Пример использования (как Python-фреймворк):**
```
Используй orchestrator-agent/python/agent_architecture_skeleton.py.
Инициализируй Orchestrator с RoutingEngine, BudgetManager, SecurityGuard.
Запусти полный workflow через /start → /plan → /execute → /reflect → /verify → /deliver.
```

---

## Выбор и установка в Codex

- CLI `skills` требует Node.js 22.20+; проверяй `node -v` перед установкой.
- Ставь навыки выборочно: по умолчанию в проект, а не глобально. Для Codex используй `-a codex`; для глобальной установки добавляй `-g` только когда нужен доступ во всех проектах.
- Рекомендуемый компактный набор: `grill-lite` из этой коллекции и точечные Superpowers skills: `test-driven-development`, `systematic-debugging`, `verification-before-completion`, `writing-plans`, `requesting-code-review`.
- Не устанавливай автоматически все 136 навыков, `using-superpowers` bootstrap или always-on hooks Ponytail. Сначала проверь содержимое, побочные эффекты, хост-совместимость и необходимость.
- `grill-lite` уже объединяет grilling + минимальный diff + TDD; отдельные `grill-me`/`grill-with-docs` обычно не нужны. Не создавай второй журнал решений поверх существующего Notion/ADR.
- Для отказа от телеметрии CLI задай `DISABLE_TELEMETRY=1`.

```bash
# Node.js >= 22.20; из корня нужного проекта
DISABLE_TELEMETRY=1 npx skills add fyh7777-jpg/ai-skills-collection --skill grill-lite -a codex
DISABLE_TELEMETRY=1 npx skills add obra/superpowers --skill test-driven-development --skill systematic-debugging --skill verification-before-completion --skill writing-plans --skill requesting-code-review -a codex
```

## Как использовать

1. **Обратитесь к навыку по имени** в запросе агенту — например, "Используй grill-me" или "Используй last30days".
2. Агент загрузит соответствующий SKILL.md и выполнит инструкции.
3. Для superpowers — загрузится автоматически при старте сессии (если сконфигурировано).
4. Для playwright-skill — потребуется предварительная установка: `cd skills/playwright-skill && npm run setup`.
5. Для last30days — для расширенных источников требуются API-ключи (базовые Reddit, HN, Polymarket работают без ключей).
6. Для orchestrator-agent — загрузите `SYSTEM_PROMPT_FINAL.md` как system prompt или используйте Python-скелет. Адаптации для OpenAI Agents SDK, CrewAI и LangGraph — в `frameworks/`.

---

## Дополнительные ресурсы

- **[DEVELOPMENT.md](./DEVELOPMENT.md)** — полная мастер-логика: архитектура системы, матрица оркестрации, 5 Quality Gates, 7 пайплайнов, 10 антипаттернов
- **[WORKFLOWS.md](./WORKFLOWS.md)** — 10 практических сценариев с готовыми промптами (копируй и вставляй)
- **[skills/orchestrator-agent/SKILL.md](./skills/orchestrator-agent/SKILL.md)** — документация мульти-агентной оркестрации
- **[skills/superpowers/](./skills/superpowers/)** — 14 поднавыков разработки (TDD, brainstorming, debugging, git-worktrees)
- **[skills/spec-kit/](./skills/spec-kit/)** — Spec-Driven Development от GitHub (9 slash-команд, 30+ интеграций)
- **[skills/agency-agents/](./skills/agency-agents/)** — 200+ AI-агентов-специалистов (14 дивизионов)
- **[skills/last30days/](./skills/last30days/)** — ресерч за 30 дней из 14+ источников
