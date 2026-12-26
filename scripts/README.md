# scripts/ — команды обслуживания (без внешних зависимостей)

| Команда | Что делает |
|---|---|
| `python3 scripts/route.py "<задача>" [--all] [--limit=N] [--json]` | Подобрать топ-5 навыков по свободной задаче (RU/EN синонимы). `--all` — включая вложенные `SKILL.md` |
| `python3 scripts/validate_skill.py skills/<name>/` | MUST-валидация одного навыка (спека agentskills.io + правила CONTRIBUTING) |
| `python3 scripts/validate_skill.py --all` | Валидация всех топ-левел навыков; сабмодули без инициализации пропускаются с пометкой |
| `python3 scripts/fix_skills.py [--dry-run]` | Идемпотентно достроить недостающий frontmatter/разделы и индексные обёртки бандлов (тело навыков не переписывает; auto-stub помечает добавленное) |
| `python3 scripts/generate_catalog.py [--check]` | Сгенерировать `catalog.json` + `CATALOG.md` из файловой системы; `--check` — только проверить свежесть (CI) |
| `python3 scripts/test_validate_skill.py` | Тесты валидатора (10) |
| `python3 scripts/test_route_evals.py` | Route-eval корпус (scripts/evals_route.json): hit-rate топ-3 ≥90% |
| `python3 scripts/check_links.py` | Относительные ссылки и пути skills/<name>/ в корневых доках |
| `python3 scripts/token_audit.py` | Токен-бюджеты авто-загрузки (AGENTS+CLAUDE ≤1500) и первой задачи |
| `python3 scripts/validate_skill.py --nested-report` | Отчёт по всем вложенным SKILL.md (не блокирующий) |
| `python3 scripts/test_route_catalog.py` | Тесты каталога (свежесть, счётчики) и роутера (RU/EN запросы) |

Требуется только Python 3.8+. PyYAML не нужен.

## Правила

- `catalog.json`/`CATALOG.md` не править руками.
- Новый навык: `fix_skills.py --dry-run` → `validate_skill.py` → `generate_catalog.py` → тесты.
- Обёртки бандлов (`<!-- generated: bundle-index -->`) пересоздаёт `fix_skills.py`.
