---
name: superpowers
description: >
  Complete software development methodology for coding agents, built on composable skills
  (obra/superpowers): spec via Socratic questioning, bite-sized implementation plans, subagent-driven
  development with two-stage review, strict RED-GREEN-REFACTOR TDD. Use when starting to build something,
  planning a feature, or debugging systematically.
version: 1.0.0
tags: [superpowers, ai-skill]
trigger: superpowers
tools: []
---
# Superpowers - Agentic Skills Framework & Software Development Methodology

Superpowers is a complete software development methodology for coding agents, built on top of composable skills. Source: https://github.com/obra/superpowers (MIT License)

## How It Works

1. When you start building something, the agent doesn't jump into writing code. Instead, it asks what you're really trying to do.
2. It teases out a spec through Socratic questioning and presents it in chunks for validation.
3. After design sign-off, it creates an implementation plan with bite-sized tasks (2-5 min each).
4. It launches subagent-driven development: fresh subagents per task with two-stage review (spec compliance, then code quality).
5. It enforces strict RED-GREEN-REFACTOR TDD throughout.

## Skills Library

All skills are in the `skills/` subdirectory. Each skill has a `SKILL.md` as its main file.

### Testing
- **skills/test-driven-development/SKILL.md** - RED-GREEN-REFACTOR cycle
- **skills/test-driven-development/testing-anti-patterns.md** - Testing anti-patterns reference

### Debugging
- **skills/systematic-debugging/SKILL.md** - 4-phase root cause process
- **skills/systematic-debugging/root-cause-tracing.md** - Root cause tracing techniques
- **skills/systematic-debugging/defense-in-depth.md** - Defense in depth
- **skills/systematic-debugging/condition-based-waiting.md** - Condition-based waiting techniques
- **skills/verification-before-completion/SKILL.md** - Ensure it's actually fixed

### Collaboration & Workflow
- **skills/using-superpowers/SKILL.md** - Bootstrap/intro to the skills system (loaded at session start)
- **skills/brainstorming/SKILL.md** - Socratic design refinement
- **skills/writing-plans/SKILL.md** - Detailed implementation plans
- **skills/executing-plans/SKILL.md** - Batch execution with checkpoints
- **skills/subagent-driven-development/SKILL.md** - Fast iteration with two-stage review
- **skills/dispatching-parallel-agents/SKILL.md** - Concurrent subagent workflows
- **skills/requesting-code-review/SKILL.md** - Pre-review checklist
- **skills/receiving-code-review/SKILL.md** - Responding to feedback
- **skills/using-git-worktrees/SKILL.md** - Parallel development branches
- **skills/finishing-a-development-branch/SKILL.md** - Merge/PR decision workflow

### Meta
- **skills/writing-skills/SKILL.md** - Create new skills following best practices
- **skills/writing-skills/anthropic-best-practices.md** - Anthropic best practices reference
- **skills/writing-skills/persuasion-principles.md** - Persuasion principles for skill writing
- **skills/writing-skills/testing-skills-with-subagents.md** - Testing methodology

## The Basic Workflow

1. **brainstorming** - Activates before writing code. Refines rough ideas through questions.
2. **using-git-worktrees** - Creates isolated workspace on new branch after design approval.
3. **writing-plans** - Breaks work into bite-sized tasks with exact file paths and verification steps.
4. **subagent-driven-development** or **executing-plans** - Dispatches fresh subagent per task with two-stage review.
5. **test-driven-development** - Enforces RED-GREEN-REFACTOR during implementation.
6. **requesting-code-review** - Reviews against plan between tasks.
7. **finishing-a-development-branch** - Verifies tests, presents merge/PR/keep/discard options.

## Philosophy

- **Test-Driven Development** - Write tests first, always
- **Systematic over ad-hoc** - Process over guessing
- **Complexity reduction** - Simplicity as primary goal
- **Evidence over claims** - Verify before declaring success

## Other Files

- **CLAUDE.md** - Contributor guidelines (AI agent instructions for PRs)
- **AGENTS.md** - Agent-specific configuration
- **GEMINI.md** - Gemini CLI configuration
- **LICENSE** - MIT License
- **hooks/** - Hook configuration files for session start, Cursor, etc.
- **README.md** - Full project README with installation instructions for all harnesses


## Как использовать

Это библиотека поднавыков в `skills/` (внутри этого пакета). Выбери поднавык под фазу: спека через расспрос → план мелкими задачами 2–5 мин → исполнение сабагентами со свежими агентами на задачу → двухстадийное ревью (spec compliance, затем code quality) → строгий RED-GREEN-REFACTOR TDD.

```
Используй superpowers.
[Задача; фаза: спека / план / реализация / отладка]
```

## Пример

### Вход
```
Используй superpowers.
Нужна фича X: сначала спека, потом план и реализация с тестами.
```

### Выход
Согласованная спека → план задачами по 2–5 мин → реализация подагентами с двухстадийным ревью и TDD.

## Ограничения

- Не пытайся исполнить всю методологию одним заходом: выбирай поднавык под текущую фазу.
- Без подтверждения спеки пользователем реализация не начинается (sign-off обязателен).
- TDD строгий: сначала падающий тест (RED), потом код (GREEN), потом рефакторинг.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Основная инструкция (этот файл) |
| `README.md` | Полное описание пакета |
| `skills/` | Библиотека поднавыков (каждый с SKILL.md) |
| `CLAUDE.md` | Гайдлайны контрибьюторов пакета |
| `AGENTS.md` | Конфигурация агентов пакета |
