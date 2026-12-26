# START HERE — вход за 60 секунд (минимум токенов)

> **Агент, прочитал этот файл — дальше читай ровно ОДИН выбранный навык.**
> Не читай `DEVELOPMENT.md`, `WORKFLOWS.md`, `worklog.md` и весь `CATALOG.md` заранее:
> это справочники по ссылкам, а не стартовая загрузка (progressive disclosure).

## Протокол (4 шага)

1. **Найди навык одной командой** (не читай каталоги целиком):
   ```bash
   python3 scripts/route.py "<задача своими словами>"
   ```
   Вернётся топ-5 вида `skills/<name>/SKILL.md`. Русский запрос поддержан (синонимы EN/RU встроены).
2. **Открой только первый подходящий `SKILL.md`** и следуй ему. Если это `bundle` — он сам покажет таблицу вложенных навыков; открой ровно один вложенный.
3. **Сомневаешься между кандидатами** — загляни в таблицу решений ниже или запусти `route.py --all "<задача>"` (включая вложенные).
4. **Сдача** — по формату навыка; нет формата — коротко: сделано / как проверял / что не проверено.

Бюджет входа: этот файл + 1 `SKILL.md`. Всё остальное — только если навык сам сослался.

## Таблица решений: задача → навык

| Задача | Навык |
|---|---|
| Сырая идея, проверить план, «прожарь» | `grill-lite` (быстро) · `grill-me` (глубоко, вопрос за вопросом) |
| Нетривиальная разработка: минимум кода + тест | `grill-lite` |
| Сложный проект, декомпозиция, несколько ролей | `orchestrator-agent` |
| Методология: план → TDD → review → merge | `superpowers` |
| Спецификация до кода (SDD) | `spec-kit` ⚠️ сабмодуль, см. ниже |
| Детальный план по задачам 2–5 мин | `writing-plans` |
| Приложение Next.js/TS/Tailwind | `fullstack-dev` |
| Браузерное тестирование, проверить страницы | `playwright-skill` |
| Code review перед мержем | `coderabbit-skills` |
| Ресёрч: тренды/конкуренты за 30 дней | `last30days` |
| Веб-поиск / чтение страниц | `web-search` / `web-reader` |
| Word / PDF / PowerPoint / Excel | `docx` · `pdf` · `ppt`/`pptx` · `xlsx` |
| Графики и диаграммы | `charts` |
| SEO, контент-маркетинг, email, посты в соцсети | `claude-seo` · `seo-content-writer` · `email-marketing-bible` · `postiz-agent` |
| Генерация изображений / видео / аудио | `image-generation` · `video-generation` · `tts` |
| Транскрипция аудио в текст | `asr` |
| Анализ изображений | `vlm` |
| Чат/LLM через z-ai | `llm` |
| Безопасность навыка/агента перед установкой | `skill-vetter` · `clawmoat` |
| Создать новый навык с evals | `skill-creator` / `skill-creator-anthropic`, шаблон — `CONTRIBUTING.md` |
| Контекст между сессиями | `handoff`, память — `mem0` |
| Человеческий текст без AI-признаков | `humanizer` |
| Финансы/акции | `finance` · `stock-analysis-skill` |
| Не нашёл задачу выше | `python3 scripts/route.py "<задача>"` |

Полный список (136): `CATALOG.md` — сгенерирован, читай через поиск/роутер, не целиком.

## Типы директорий в `skills/`

| Тип | Сколько | Что открыть |
|---|---|---|
| `leaf` — один навык | 87 | `skills/<name>/SKILL.md` |
| `bundle` — пакет вложенных | 47 | `skills/<name>/SKILL.md` (индекс) → ровно один вложенный |
| `submodule` — внешний репозиторий | 2 | `spec-kit`, `agency-agents`: сначала `git submodule update --init skills/spec-kit` (только если реально нужен); точки входа после init — [docs/submodules.md](docs/submodules.md) |

Всего в дереве 687 `SKILL.md` (включая вложенные). Источник правды по составу — `catalog.json` (генератор, не руки).

## Мастер-цикл и гейты (кратко)

```
GATHER → DECOMPOSE → DEBATE → DELEGATE → EXECUTE → REFLECT → SYNTHESIZE → VERIFY → DELIVER
```
Гейты: Pre-Dev (`grill-lite`/`last30days`/`spec-kit`) → Pre-Commit (`superpowers`, self-refine) → Pre-Merge (`coderabbit-skills`+`playwright-skill`+`clawmoat`) → Pre-Deploy (`skill-vetter`) → Post (`handoff`/`mem0`). Детали и пайплайны по типам задач — `DEVELOPMENT.md` (открывать при работе над архитектурой процесса, не на старте задачи).

## Команды обслуживания

```bash
python3 scripts/route.py "<задача>"            # подобрать навык без чтения каталогов
python3 scripts/validate_skill.py skills/<name>/   # проверить навык (MUST из CONTRIBUTING)
python3 scripts/validate_skill.py --all        # все топ-левел навыки
python3 scripts/fix_skills.py --dry-run        # что авто-фикс изменит (без записи)
python3 scripts/generate_catalog.py            # перегенерировать catalog.json + CATALOG.md
python3 scripts/generate_catalog.py --check    # каталог свеж? (CI)
python3 scripts/test_validate_skill.py && python3 scripts/test_route_catalog.py
```

## Добавить новый навык (6 шагов)

1. `skills/<kebab-name>/SKILL.md` по шаблону из `CONTRIBUTING.md` (`name` == папка, описание с «Use when…», `trigger`, разделы «Как использовать / Пример / Ограничения»).
2. `python3 scripts/fix_skills.py --dry-run` → при необходимости без `--dry-run`.
3. `python3 scripts/validate_skill.py skills/<name>/` — PASS.
4. `python3 scripts/generate_catalog.py` (каталог генерируется, руками его не правят).
5. Категория нового навыка — при необходимости в `scripts/generate_catalog.py` (`FALLBACK_CATEGORIES`) или в карту `DEVELOPMENT.md`.
6. Тесты + PR.
