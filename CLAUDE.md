# CLAUDE.md — инструкции агенту (тонкий роутер)

> Этот файл загружается автоматически — поэтому он короткий. Старт задачи: **`START_HERE.md`**, подбор навыка: **`python3 scripts/route.py "<задача>"`**, дальше — ровно один `skills/<name>/SKILL.md`. `DEVELOPMENT.md`/`WORKFLOWS.md`/`CATALOG.md` целиком на старте не читать.

## Проект

`ai-skills-collection` — 136 топ-левел директорий навыков (87 leaf · 47 bundle · 2 submodule; всего 687 `SKILL.md`) для chat.a.ai (Z.ai), Claude Code, Cline, Cursor, Windsurf и других SKILL.md-платформ. Стандарт: [agentskills.io](https://agentskills.io/specification), безопасность — OWASP AST10 (`skill-vetter`, `clawmoat`).

## Конвенции

- Русский язык с пользователем.
- Навык выбирай по `START_HERE.md`/`route.py`, загружай один `SKILL.md` (progressive disclosure: метаданные → тело → референсы по требованию).
- Новые навыки и правки в `skills/` — только по явному запросу; доработка существующих — через `scripts/fix_skills.py`, проверка — `scripts/validate_skill.py`.
- `catalog.json` и `CATALOG.md` генерируются (`scripts/generate_catalog.py`) — руками не редактировать.
- Перед любым «готово»: свежие доказательства проверки (тесты/валидатор/прогон), непроверенное помечай честно.

## Среда Z.ai (если применимо)

SDK `z-ai-web-dev-sdk`: `zai.chat.completions.create()`, `createVision()`, `zai.audio.tts.create()`, `asr.create()`, `zai.images.generations.create()`, `zai.video.generations.create()`, `zai.functions.invoke('web_search'|'page_reader', …)`. Навыки-обёртки: `llm`, `vlm`, `tts`, `asr`, `image-generation`, `video-generation`, `web-search`, `web-reader`.

## Антипаттерны

Не читай весь репозиторий ради одной задачи · не пиши код без спецификации для нетривиальных задач (`grill-lite`/`spec-kit`) · не коммить без проверки · не доверяй сгенерированному тексту без `humanizer`, когда важен человеческий стиль · не теряй контекст между сессиями (`handoff`/`mem0`).

## Ссылки

`START_HERE.md` (вход) · `AGENTS.md` (роутер) · `CATALOG.md` (список) · `DEVELOPMENT.md` (мастер-логика, справочник) · `WORKFLOWS.md` (сценарии) · `CONTRIBUTING.md` (шаблон навыка) · `scripts/README.md` (команды).
