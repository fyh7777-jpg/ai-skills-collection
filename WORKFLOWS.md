# WORKFLOWS.md — Практические сценарии использования

> Справочник сценариев. Старт любой задачи — `START_HERE.md` + `scripts/route.py`; сюда приходи за готовым многошаговым рецептом.

> **Пошаговые инструкции для типовых задач.** Каждый сценарий — готовый к использованию рецепт.
> Скопируй промпт, вставь в агент, получи результат.

---

## Быстрый старт

### Я впервые — с чего начать?

```
Шаг 1: Прочитай AGENTS.md — каталог всех навыков
Шаг 2: Прочитай DEVELOPMENT.md — мастер-логика разработки
Шаг 3: Выбери сценарий ниже, подходящий к твоей задаче
Шаг 4: Скопируй промпт и вставь в агент
```

---

## Сценарий 1: Запуск нового проекта с нуля

### Цель: Полный цикл от идеи до рабочего прототипа

```
=== ФАЗА 1: ИДЕЯ (5-10 минут) ===

Используй grill-me.
Идея: [твоя идея]
Проверь: целевая аудитория, MVP, монетизация, техническая осуществимость,
риски, критерии готовности. Пока бриф сырой, код не пиши.

=== ФАЗА 2: РЕСЕРЧ (10-15 минут) ===

Используй last30days.
Тема: [твоя ниша/домен]
Дай выжимку: тренды, конкуренты, GitHub, продукты, споры.

Используй web-search.
Запрос: "[конкурент] alternatives 2026"
Найди 5-10 альтернатив с описанием и ценой.

=== ФАЗА 3: СПЕЦИФИКАЦИЯ (15-20 минут) ===

Используй spec-kit.
/speckit.constitution — загрузи конституцию проекта
/speckit.specify — напиши спецификацию для основного модуля
/speckit.clarify — уточни неопределённости

Используй superpowers/writing-plans.
Напиши детальный план реализации. Задачи по 2-5 минут.
Включи: setup, модели, API, UI, тесты, деплой.

=== ФАЗА 4: РАЗРАБОТКА (основная часть) ===

Используй fullstack-dev.
Создай Next.js приложение: [описание из спецификации]
Tech stack: Next.js 16 + TypeScript + Tailwind CSS + Prisma + PostgreSQL
Шаги: setup → модели БД → API routes → UI компоненты → интеграция

=== ФАЗА 5: КАЧЕСТВО (15-20 минут) ===

Используй playwright-skill.
Открой http://localhost:3000
Проверь: десктоп (1920x1080), мобильная (375x667), формы, навигация.

Используй coderabbit-skills.
Сделай code review: security, performance, test coverage, maintainability.

=== ФАЗА 6: КОНТЕКСТ (2 минуты) ===

Используй handoff.
Обнови HANDOFF.md: цель, прогресс, решения, проблемы, следующие шаги.
```

**Итого:** ~2-4 часа для прототипа (vs 2-4 недели вручную).

---

## Сценарий 2: Code Review и исправление багов

### Цель: Глубокий анализ и исправление проблем в существующем коде

```
=== АНАЛИЗ ===

Используй superpowers/systematic-debugging.
Проблема: [описание бага]
4-фазный поиск: воспроизвести → изолировать → найти корневую причину → исправить.

=== PARALLEL REVIEW (максимальная глубина) ===

Запусти параллельно 3 агента:

Агент 1: Используй coderabbit-skills.
Фокус: security vulnerabilities, injection risks, auth problems.

Агент 2: Используй playwright-skill.
Фокус: UI баги, битые ссылки, формы, responsive.

Агент 3: Используй coderabbit-skills.
Фокус: performance, memory leaks, N+1 queries, bundle size.

Синтезируй результаты в единый отчёт с приоритетами.
```

---

## Сценарий 3: Создание документации

### Цель: Полный набор документов для проекта

```
=== README ===

Используй beautiful-prose.
Напиши README.md для проекта: обзор, установка, использование, API, архитектура.
Стиль: clean, concise, no AI-tics.

=== ТЕХНИЧЕСКАЯ ДОКУМЕНТАЦИЯ ===

Используй docx.
Создай техническую документацию: архитектура, API reference, deployment guide.

=== СПЕЦИФИКАЦИЯ ===

Используй pdf.
Создай PDF-спецификацию продукта: требования, use cases, wireframes, timeline.

=== ПРЕЗЕНТАЦИЯ ===

Используй frontend-slides.
Создай HTML-презентацию для питча: problem → solution → market → team → ask.

=== ДАШБОРД / ДИАГРАММЫ ===

Используй charts.
Создай: архитектурную диаграмму, flowchart пользовательских сценариев,
ER-диаграмму БД.

=== ТАБЛИЦЫ С ДАННЫМИ ===

Используй xlsx.
Создай spreadsheet: roadmap, budget, team allocation, KPI tracker.
```

---

## Сценарий 4: Маркетинговая кампания

### Цель: Запуск продукта на рынок

```
=== АНАЛИЗ РЫНКА ===

Используй market-research-reports.
Создай отчёт: размер рынка, сегменты, конкуренты, тренды, барьеры входа.

Используй content-strategy.
Разработай контент-стратегию: каналы, форматы, частота, tone of voice.

=== КОНТЕНТ ===

Используй blog-writer + seo-content-writer.
Напиши 3 статьи: overview, comparison, tutorial.
Каждая: SEO-оптимизирована, 1500+ слов, internal linking.

Используй beautiful-prose / humanizer.
Полируй текст: удали AI-признаки, сделай natural.

=== ЛЕНДИНГ ===

Используй fullstack-dev.
Создай лендинг: hero + features + pricing + testimonials + CTA.
Включи: SEO meta tags, Open Graph, structured data.

Используй claude-seo.
Оптимизируй: keywords, meta descriptions, heading structure, internal links.

=== EMAIL КАМПАНИЯ ===

Используй email-marketing-bible.
Создай welcome sequence: 5 писем (welcome → value → social proof → offer → urgency).

Используй resend-skills.
Настрой отправку через Resend API.

=== МУЛЬТИ-КАНАЛ ===

Используй postiz-agent.
Опубликуй в 28+ каналов: X, LinkedIn, Reddit, Instagram, YouTube, Medium, Dev.to.
Формат: адаптировать под каждый канал.

Используй tweetclaw.
Создай тред из 10 твитов: хук → проблема → решение → фичи → CTA.
```

---

## Сценарий 5: Mobile App (iOS)

### Цель: От идеи до App Store

```
=== ПЛАНИРОВАНИЕ ===

Используй pm-skills-digidai + pm-skills-phuryn.
User stories, acceptance criteria, metrics.

Используй product-manager-skills-deanpeters.
Competitive analysis, positioning, go-to-market strategy.

=== ДИЗАЙН ===

Используй ui-ux-pro-max.
Прототип: user flows, wireframes, interaction patterns.

Используй visual-design-foundations.
Design system: colors, typography, spacing, components.

=== РАЗРАБОТКА ===

Используй fullstack-dev.
Бэкенд + API: auth, data storage, push notifications.

Используй ios-simulator.
Тестирование на симуляторе: iPhone 15, iPad Air.

=== ПРЕД-АППСТОР ===

Используй ios-accessibility-audit.
Проверь: VoiceOver, Dynamic Type, contrast, focus management.

Используй app-store-preflight.
Проверь: metadata, subscriptions, privacy manifest, entitlements, design compliance.

=== ЗАПУСК ===

Используй aso-skills.
Оптимизируй: название, ключевые слова, скриншоты, описание, отзывы.

Использук youtube-clipper.
Создай App Preview видео (15-30 секунд).
```

---

## Сценарий 6: Научная работа / Отчёт

### Цель: Полный исследовательский пайплайн

```
=== ПОИСК ИСТОЧНИКОВ ===

Используй aminer-academic-search.
Найди 20 релевантных статей по теме: [тема].
Критерии: за последние 3 года, цитирование > 50.

Используй aminer-daily-paper.
Получи персональные рекомендации по теме.

Используй web-search.
Найди: grey literature, reports, datasets, GitHub repos.

=== АНАЛИЗ ===

Используй web-reader.
Извлеки контент из 10 ключевых URL.

Используй notebooklm-skill.
Загрузи источники в NotebookLM, задай вопросы с цитированием.

=== НАПИСАНИЕ ===

Используй docx.
Создай документ: введение, литературный обзор, методология, результаты,
обсуждение, заключение. 8000+ слов.

Используй beautiful-prose.
Полируй: academic tone, no AI-tics, proper citations.

=== ВИЗУАЛИЗАЦИЯ ===

Используй charts.
Создай: trend chart, comparison chart, correlation heatmap.

Используй xlsx.
Таблицы: dataset summary, statistical results, comparison matrix.

=== ПРЕЗЕНТАЦИЯ ===

Используй ppt.
Создай слайды: 15-20 слайдов, academic style, graphs, citations.

Используй translate-book.
Переведи на [язык] при необходимости.
```

---

## Сценарий 7: Аудит и улучшение существующего проекта

### Цель: Комплексный аудит и модернизация

```
=== АУДИТ КОДА ===

Используй coderabbit-skills.
Полный аудит: security, performance, maintainability, test coverage.
Приоритизируй issues: critical → major → minor.

=== АУДИТ UI/UX ===

Используй playwright-skill.
Тестируй все пользовательские сценарии.
Зафиксируй: битые ссылки, неработающие формы, responsive issues.

=== АУДИТ БЕЗОПАСНОСТИ ===

Используй skill-vetter.
Проверь: dependencies (CVE), auth flows, data handling, input validation.

Используй ffuf-skill.
Фаззинг: найди скрытые endpoints, открытые директории.

=== АУДИТ SEO ===

Используй claude-seo.
Аудит: meta tags, structured data, page speed, mobile-friendly,
internal links, keyword coverage.

=== АУДИТ КОНТЕНТА ===

Используй humanizer.
Проверь весь текстовый контент на AI-признаки.
Исправь: сделай natural, добавь voice.

=== ПЛАН УЛУЧШЕНИЙ ===

Используй writing-plans.
Создай план: приоритизированный список улучшений с оценкой effort/impact.

Используй charlie-cfo.
Оцени ROI каждого улучшения: стоимость реализации vs потенциальный эффект.
```

---

## Сценарий 8: Мульти-агентная оркестрация

### Цель: Использование orchestrator-agent для сложных задач

```
=== ЗАПУСК ОРКЕСТРАТОРА ===

Загрузи skills/orchestrator-agent/prompts/SYSTEM_PROMPT_FINAL.md
как system prompt.

=== ПОЛНЫЙ ЦИКЛ ===

/start
Анализируй задачу: [описание]
Задай уточняющие вопросы до 95% уверенности.

/plan
Декомпозируй на атомарные шаги.
Определи: dependencies, parallel_safe, success_criteria, model_config.

/execute
Запусти: parallel_safe шаги параллельно, остальные последовательно.

/reflect
SELF_REFINE (max 3 итерации) + REVERSE_PROMPTING + SELF_PLAY.
Сравни оригинал и улучшенную версию.

/verify
Проверь по 5 dimensions: factual, logical, complete, format, consistency.

/deliver
Финальный результат + how_it_was_done + limitations/risks + metrics.

=== CHECKPOINTING ===

/save — сохранить прогресс
/resume [id] — продолжить с конкретной фазы
```

---

## Сценарий 9: Создание нового навыка

### Цель: Расширить коллекцию навыков

```
=== БЕЗОПАСНОСТЬ ===

Используй skill-vetter.
Проверь идею навыка на безопасность: permissions, data access, risks.

=== СОЗДАНИЕ ===

Используй skill-creator-anthropic.
Захвати интент → проведи интервью → напиши SKILL.md → создай тест-кейсы.

Структура SKILL.md:
---
name: my-skill
description: When to invoke this skill
allowed-tools: [...]
---
# Skill instructions

### Запуск evals

Запусти бенчмарки: навык на N тестовых задачах.
Сравни результаты: score, latency, cost.

### Оптимизация описания

Улучши description для лучшего триггеринга.

=== ИНТЕГРАЦИЯ ===

Обнови AGENTS.md: добавь описание навыка.
Обнови DEVELOPMENT.md: добавь в матрицу оркестрации.
Проверь кросс-зависимости с другими навыками.

=== ФИНАЛЬНАЯ ПРОВЕРКА ===

Используй skill-vetter.
Финальная проверка: permissions, injection risks, data handling.
```

---

## Сценарий 10: Автоматизация рутины

### Цель: Настроить автоматические пайплайны

```
=== CODE REVIEW ON PR ===

При создании PR → автоматически coderabbit-skills → review comment.
Настроить через hooks или CI/CD.

=== ДЕПЛОЙ ПРОВЕРКА ===

При push в main → playwright-skill → smoke tests → report.
Настроить через GitHub Actions.

=== ДАШБОРД МЕТРИК ===

Используй charts.
Создай автоматический дашборд: код-coverage, bug rate, deploy frequency.

=== РЕСЕРЧ-ДИДЖЕСТ ===

Используй last30days.
Настрой еженедельный ресерч: "AI agent trends" → digest email.

=== СОЦСЕТИ АВТО ===

Используй postiz-agent.
Настрой расписание публикаций: 3 поста/неделю в 5 каналов.

=== ЗАДАЧИ ИЗ LINEAR ===

Используй linear-skill.
Автоматически: read tickets → implement → update status.
```

---

## Матрица быстрого доступа

| Задача | Первый навык | Второй навык | Время |
|--------|-------------|-------------|-------|
| "У меня идея" | `grill-me` | `last30days` | 15 мин |
| "Нужен план" | `writing-plans` | `spec-kit` | 20 мин |
| "Сделай сайт" | `fullstack-dev` | `playwright-skill` | 2-4 часа |
| "Проверь код" | `coderabbit-skills` | `playwright-skill` | 15 мин |
| "Напиши статью" | `blog-writer` | `seo-content-writer` | 30 мин |
| "Сделай презентацию" | `frontend-slides` | `charts` | 30 мин |
| "Запусти маркетинг" | `claude-seo` | `postiz-agent` | 1-2 часа |
| "Найди исследования" | `aminer-academic-search` | `notebooklm-skill` | 20 мин |
| "Создай мобильное приложение" | `pm-skills` | `ios-simulator` | 3-6 часов |
| "Аудит проекта" | `coderabbit-skills` | `skill-vetter` | 30 мин |
| "Создай навык" | `skill-creator-anthropic` | `skill-vetter` | 1-2 часа |
