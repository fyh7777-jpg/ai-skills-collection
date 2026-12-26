# Сабмодули: spec-kit и agency-agents

Две топ-левел директории — внешние репозитории (зафиксированные коммиты в `.gitmodules`, URL сверены с GitHub). По умолчанию **не инициализированы** (экономия места и токенов): в каталоге они `kind: submodule`, `skill_md: null`, поля `upstream`/`init_command` заполнены.

## Инициализация (только если навык реально нужен)

```bash
git submodule update --init skills/spec-kit
git submodule update --init skills/agency-agents
```

## skills/spec-kit (github/spec-kit @6322a4d)

Это **не одиночный SKILL.md**, а тул-кит Spec-Driven Development (CLI, шаблоны, воркфлоу). После init:

| Вход | Что там |
|---|---|
| `skills/spec-kit/README.md` | Установка и slash-команды (`/speckit.*`) |
| `skills/spec-kit/spec-driven.md` | Философия SDD |
| `skills/spec-kit/AGENTS.md` | Инструкции тул-кита для агентов |
| `skills/spec-kit/templates/`, `workflows/`, `docs/` | Шаблоны и документация |

Сценарий использования в этом репозитории — `WORKFLOWS.md` (сценарий 1, фаза 3).

## skills/agency-agents (msitarzewski/agency-agents @783f6a7)

Это **не одиночный SKILL.md**, а библиотека агент-профилей по дивизионам. После init:

| Вход | Что там |
|---|---|
| `skills/agency-agents/README.md` | Карта дивизионов и установка |
| `skills/agency-agents/<division>/*.md` | Профили специалистов (academic, design, engineering, finance, game-development, marketing, paid-media, product, project-management, sales, spatial-computing, specialized, strategy, support, testing) |
| `skills/agency-agents/integrations/<platform>/` | Адаптеры под платформы (claude-code, cursor, aider, antigravity, gemini-cli, github-copilot, kimi…) |

Открывай ровно один профиль из нужного дивизиона под задачу, а не всё дерево.

## Почему не вендорить в дерево

Оба репозитория большие и обновляются апстримом; сабмодуль держит зафиксированную версию без раздувания этого репозитория и без потерь при последующем апдейте пина (`git submodule update` на новый коммит — одной записью в индексе).
