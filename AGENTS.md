# AGENTS.md — роутер (не каталог)

> Этот файл агенты грузят автоматически, поэтому он короткий. Полный каталог сгенерирован в `CATALOG.md`/`catalog.json`, глубокая логика — в `DEVELOPMENT.md`.
>
> **Первый шаг любой задачи: `START_HERE.md` → `python3 scripts/route.py "<задача>"` → ровно один `SKILL.md`.**

- Топ-левел: **136** (87 leaf · 47 bundle · 2 submodule), всего `SKILL.md` в дереве: 687. Категорий: 10.
- Язык общения с пользователем — русский.
- Навыки не создавай и не изменяй без явного запроса пользователя; чини — только через `scripts/fix_skills.py` + валидатор.
- `catalog.json`/`CATALOG.md` руками не правь — перегенерируй (`scripts/generate_catalog.py`).

## Куда идти

| Нужно | Файл |
|---|---|
| Подобрать навык под задачу | `START_HERE.md` (таблица решений) или `route.py` |
| Полный список навыков | `CATALOG.md` (через поиск; целиком не читать) |
| Как устроена разработка: воркфлоу, гейты, пайплайны | `DEVELOPMENT.md` (справочник) |
| Готовые сценарии промптами | `WORKFLOWS.md` (справочник) |
| Создать свой навык | `CONTRIBUTING.md` |
| История изменений | `worklog.md` |

## Ядро (Tier 1)

`grill-lite` (выравнивание + минимальный код) · `grill-me` · `orchestrator-agent` · `superpowers` · `spec-kit`⚠️сабмодуль · `writing-plans` · `playwright-skill` · `coderabbit-skills` · `handoff` · `last30days`

## Проверка перед сдачей

```bash
python3 scripts/validate_skill.py skills/<изменённый-навык>/
python3 scripts/test_validate_skill.py && python3 scripts/test_route_catalog.py && python3 scripts/test_route_evals.py
python3 scripts/check_links.py && python3 scripts/token_audit.py
python3 scripts/generate_catalog.py --check   # каталог не отстал от skills/
```
