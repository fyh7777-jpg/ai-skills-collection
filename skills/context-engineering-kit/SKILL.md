---
name: context-engineering-kit
description: >
  Bundle index: 63 nested skills (agent-evaluation,
  apply-anthropic-skill-best-practices, context-engineering, create-agent,
  create-command, create-hook…). Use when the user needs one of these skills
  or mentions context engineering kit: open exactly one nested SKILL.md from
  the table below.
version: 1.0.0
tags: [bundle, context, engineering]
trigger: >
  context-engineering-kit, agent-evaluation,
  apply-anthropic-skill-best-practices, context-engineering, create-agent,
  create-command, create-hook, create-rule, create-skill,
  create-workflow-command
tools: []
---

<!-- generated: bundle-index (scripts/fix_skills.py) — не редактировать руками; пересоздаётся из вложенных SKILL.md -->

# context-engineering-kit — индекс бандла

Это **не один навык**, а пакет из 63 вложенных навыков. По принципу progressive disclosure читай ровно один нужный `SKILL.md` из таблицы — весь пакет читать не нужно.

## Как использовать

```
Используй context-engineering-kit.
[Задача; нужен вложенный навык: agent-evaluation]
```

## Пример

### Вход
```
Используй context-engineering-kit.
Нужно: agent-evaluation.
```

### Выход
Открыт один вложенный SKILL.md из таблицы ниже; работа идёт по нему.

## Точки входа пакета

- `README.md` — точка входа пакета (README.md)
- `CLAUDE.md` — точка входа пакета (CLAUDE.md)

## Вложенные навыки

| Навык | Путь | Что делает |
|-------|------|------------|
| `agent-evaluation` | `plugins/customaize-agent/skills/agent-evaluation/SKILL.md` | Evaluate and improve Claude Code commands, skills, and agents. Use when testing prompt effectiveness, validati |
| `apply-anthropic-skill-best-practices` | `plugins/customaize-agent/skills/apply-anthropic-skill-best-practices/SKILL.md` | Comprehensive guide for skill development based on Anthropic's official best practices - use for complex skill |
| `context-engineering` | `plugins/customaize-agent/skills/context-engineering/SKILL.md` | Understand the components, mechanics, and constraints of context in agent systems. Use when writing, editing,  |
| `create-agent` | `plugins/customaize-agent/skills/create-agent/SKILL.md` | Comprehensive guide for creating Claude Code agents with proper structure, triggering conditions, system promp |
| `create-command` | `plugins/customaize-agent/skills/create-command/SKILL.md` | Interactive assistant for creating new Claude commands with proper structure, patterns, and MCP tool integrati |
| `create-hook` | `plugins/customaize-agent/skills/create-hook/SKILL.md` | Create and configure git hooks with intelligent project analysis, suggestions, and automated testing. Use when |
| `create-rule` | `plugins/customaize-agent/skills/create-rule/SKILL.md` | Use when found gap or repetative issue, that produced by you or implemenataion agent. Esentially use it each t |
| `create-skill` | `plugins/customaize-agent/skills/create-skill/SKILL.md` | Guide for creating effective skills. This command should be used when users want to create a new skill (or upd |
| `create-workflow-command` | `plugins/customaize-agent/skills/create-workflow-command/SKILL.md` | Create a workflow command that orchestrates multi-step execution through sub-agents with file-based task promp |
| `prompt-engineering` | `plugins/customaize-agent/skills/prompt-engineering/SKILL.md` | Use this skill when you writing commands, hooks, skills for Agent, or prompts for sub agents or any other LLM  |
| `test-prompt` | `plugins/customaize-agent/skills/test-prompt/SKILL.md` | Use when creating or editing any prompt (commands, hooks, skills, subagent instructions) to verify it produces |
| `test-skill` | `plugins/customaize-agent/skills/test-skill/SKILL.md` | Use when creating or editing skills, before deployment, to verify they work under pressure and resist rational |
| `thought-based-reasoning` | `plugins/customaize-agent/skills/thought-based-reasoning/SKILL.md` | Use when tackling complex reasoning tasks requiring step-by-step logic, multi-step arithmetic, commonsense rea |
| `update-docs` | `plugins/docs/skills/update-docs/SKILL.md` | Update and maintain project documentation for local code changes using multi-agent workflow with tech-writer a |
| `write-concisely` | `plugins/docs/skills/write-concisely/SKILL.md` | Apply writing rules to any documentation that humans will read. Makes your writing clearer, stronger, and more |
| `actualize` | `plugins/fpf/skills/actualize/SKILL.md` | Reconcile the project's FPF state with recent repository changes. Use when the user asks for actualize or ment |
| `decay` | `plugins/fpf/skills/decay/SKILL.md` | Manage evidence freshness by identifying stale decisions and providing governance actions. Use when the user a |
| `propose-hypotheses` | `plugins/fpf/skills/propose-hypotheses/SKILL.md` | Execute complete FPF cycle from hypothesis generation to decision. Use when the user asks for propose hypothes |
| `query` | `plugins/fpf/skills/query/SKILL.md` | Search the FPF knowledge base and display hypothesis details with assurance information. Use when the user ask |
| `reset` | `plugins/fpf/skills/reset/SKILL.md` | Reset the FPF reasoning cycle to start fresh. Use when the user asks for reset or mentions reset. |
| `status` | `plugins/fpf/skills/status/SKILL.md` | Display the current state of the FPF knowledge base. Use when the user asks for status or mentions status. |
| `analyze-issue` | `plugins/git/skills/analyze-issue/SKILL.md` | Analyze a GitHub issue and create a detailed technical specification. Use when the user asks for analyze issue |
| `attach-review-to-pr` | `plugins/git/skills/attach-review-to-pr/SKILL.md` | Add line-specific review comments to pull requests using GitHub CLI API. Use when the user asks for attach rev |
| `commit` | `plugins/git/skills/commit/SKILL.md` | Create well-formatted commits with conventional commit messages and emoji. Use when the user asks for commit o |
| `create-pr` | `plugins/git/skills/create-pr/SKILL.md` | Create pull requests using GitHub CLI with proper templates and formatting. Use when the user asks for create  |
| `git-notes` | `plugins/git/skills/git-notes/SKILL.md` | Use when adding metadata to commits without changing history, tracking review status, test results, code quali |
| `git-worktrees` | `plugins/git/skills/git-worktrees/SKILL.md` | Use when working on multiple branches simultaneously, context switching without stashing, reviewing PRs while  |
| `load-issues` | `plugins/git/skills/load-issues/SKILL.md` | Load all open issues from GitHub and save them as markdown files. Use when the user asks for load issues or me |
| `analyse-problem` | `plugins/kaizen/skills/analyse-problem/SKILL.md` | Comprehensive A3 one-page problem analysis with root cause and action plan. Use when the user asks for analyse |
| `analyse` | `plugins/kaizen/skills/analyse/SKILL.md` | Auto-selects best Kaizen method (Gemba Walk, Value Stream, or Muda) for target. Use when the user asks for ana |
| `cause-and-effect` | `plugins/kaizen/skills/cause-and-effect/SKILL.md` | Systematic Fishbone analysis exploring problem causes across six categories. Use when the user asks for cause  |
| `kaizen` | `plugins/kaizen/skills/kaizen/SKILL.md` | Use when Code implementation and refactoring, architecturing or designing systems, process and workflow improv |
| `plan-do-check-act` | `plugins/kaizen/skills/plan-do-check-act/SKILL.md` | Iterative PDCA cycle for systematic experimentation and continuous improvement. Use when the user asks for pla |
| `root-cause-tracing` | `plugins/kaizen/skills/root-cause-tracing/SKILL.md` | Use when errors occur deep in execution and you need to trace back to find the original trigger - systematical |
| `why` | `plugins/kaizen/skills/why/SKILL.md` | Iterative Five Whys root cause analysis drilling from symptoms to fundamentals. Use when the user asks for why |
| `build-mcp` | `plugins/mcp/skills/build-mcp/SKILL.md` | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with externa |
| `setup-arxiv-mcp` | `plugins/mcp/skills/setup-arxiv-mcp/SKILL.md` | Guide for setup arXiv paper search MCP server using Docker MCP. Use when the user asks for setup arxiv mcp or  |
| `setup-codemap-cli` | `plugins/mcp/skills/setup-codemap-cli/SKILL.md` | Guide for setup Codemap CLI for intelligent codebase visualization and navigation. Use when the user asks for  |
| `setup-context7-mcp` | `plugins/mcp/skills/setup-context7-mcp/SKILL.md` | Guide for setup Context7 MCP server to load documentation for specific technologies. Use when the user asks fo |
| `setup-serena-mcp` | `plugins/mcp/skills/setup-serena-mcp/SKILL.md` | Guide for setup Serena MCP server for semantic code retrieval and editing capabilities. Use when the user asks |
| `critique` | `plugins/reflexion/skills/critique/SKILL.md` | Comprehensive multi-perspective review using specialized judges with debate and consensus building. Use when t |
| `memorize` | `plugins/reflexion/skills/memorize/SKILL.md` | Curates insights from reflections and critiques into CLAUDE.md using Agentic Context Engineering. Use when the |
| `reflect` | `plugins/reflexion/skills/reflect/SKILL.md` | Reflect on previus response and output, based on Self-refinement framework for iterative improvement with comp |
| `review-local-changes` | `plugins/review/skills/review-local-changes/SKILL.md` | Comprehensive review of local uncommitted changes using specialized agents with code improvement suggestions.  |
| `review-pr` | `plugins/review/skills/review-pr/SKILL.md` | Comprehensive pull request review using specialized agents. Use when the user asks for review pr or mentions r |
| `do-and-judge` | `plugins/sadd/skills/do-and-judge/SKILL.md` | Execute a task with sub-agent implementation and LLM-as-a-judge verification with automatic retry loop. Use wh |
| `do-competitively` | `plugins/sadd/skills/do-competitively/SKILL.md` | Execute tasks through competitive multi-agent generation, meta-judge evaluation specification, multi-judge eva |
| `do-in-parallel` | `plugins/sadd/skills/do-in-parallel/SKILL.md` | Launch multiple sub-agents in parallel to execute tasks across files or targets with intelligent model selecti |
| `do-in-steps` | `plugins/sadd/skills/do-in-steps/SKILL.md` | Execute complex tasks through sequential sub-agent orchestration with intelligent model selection, meta-judge  |
| `judge-with-debate` | `plugins/sadd/skills/judge-with-debate/SKILL.md` | Evaluate solutions through multi-round debate between independent judges until consensus. Use when the user as |
| `judge` | `plugins/sadd/skills/judge/SKILL.md` | Launch a meta-judge then a judge sub-agent to evaluate results produced in the current conversation. Use when  |
| `launch-sub-agent` | `plugins/sadd/skills/launch-sub-agent/SKILL.md` | Launch an intelligent sub-agent with automatic model selection based on task complexity, specialized agent mat |
| `multi-agent-patterns` | `plugins/sadd/skills/multi-agent-patterns/SKILL.md` | Design multi-agent architectures for complex tasks. Use when single-agent context limits are exceeded, when ta |
| `subagent-driven-development` | `plugins/sadd/skills/subagent-driven-development/SKILL.md` | Use when executing implementation plans with independent tasks in the current session or facing 3+ independent |
| `tree-of-thoughts` | `plugins/sadd/skills/tree-of-thoughts/SKILL.md` | Execute tasks through systematic exploration, pruning, and expansion using Tree of Thoughts methodology with m |
| `add-task` | `plugins/sdd/skills/add-task/SKILL.md` | creates draft task file in .specs/tasks/draft/ with original user intent. Use when the user asks for add task  |
| `brainstorm` | `plugins/sdd/skills/brainstorm/SKILL.md` | Use when creating or developing, before writing code or implementation plans - refines rough ideas into fully- |
| `create-ideas` | `plugins/sdd/skills/create-ideas/SKILL.md` | Generate ideas in one shot using creative sampling. Use when the user asks for create ideas or mentions create |
| `implement-task` | `plugins/sdd/skills/implement-task/SKILL.md` | Implement a task with automated LLM-as-Judge verification for critical steps. Use when the user asks for imple |
| `plan-task` | `plugins/sdd/skills/plan-task/SKILL.md` | Refine, parallelize, and verify a draft task specification into a fully planned implementation-ready task. Use |
| `fix-tests` | `plugins/tdd/skills/fix-tests/SKILL.md` | Systematically fix all failing tests after business logic changes or refactoring. Use when the user asks for f |
| `test-driven-development` | `plugins/tdd/skills/test-driven-development/SKILL.md` | Use when implementing any feature or bugfix, before writing implementation code - write the test first, watch  |
| `write-tests` | `plugins/tdd/skills/write-tests/SKILL.md` | Systematically add test coverage for all local code changes using specialized review and development agents. A |

## Ограничения

- Это индекс: не выполняй работу сам и не читай все вложенные SKILL.md подряд — выбери один по таблице.
- Если нужного навыка в таблице нет — ищи через `scripts/route.py` по всему репозиторию.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Этот индекс бандла |
| `plugins/customaize-agent/skills/agent-evaluation/SKILL.md` | Вложенный навык |
| `plugins/customaize-agent/skills/apply-anthropic-skill-best-practices/SKILL.md` | Вложенный навык |
| `plugins/customaize-agent/skills/context-engineering/SKILL.md` | Вложенный навык |
| `plugins/customaize-agent/skills/create-agent/SKILL.md` | Вложенный навык |
| `plugins/customaize-agent/skills/create-command/SKILL.md` | Вложенный навык |
| `plugins/customaize-agent/skills/create-hook/SKILL.md` | Вложенный навык |
| `plugins/customaize-agent/skills/create-rule/SKILL.md` | Вложенный навык |
| `plugins/customaize-agent/skills/create-skill/SKILL.md` | Вложенный навык |
| `plugins/customaize-agent/skills/create-workflow-command/SKILL.md` | Вложенный навык |
| `plugins/customaize-agent/skills/prompt-engineering/SKILL.md` | Вложенный навык |
| `plugins/customaize-agent/skills/test-prompt/SKILL.md` | Вложенный навык |
| `plugins/customaize-agent/skills/test-skill/SKILL.md` | Вложенный навык |
| `plugins/customaize-agent/skills/thought-based-reasoning/SKILL.md` | Вложенный навык |
| `plugins/docs/skills/update-docs/SKILL.md` | Вложенный навык |
| `plugins/docs/skills/write-concisely/SKILL.md` | Вложенный навык |
| `plugins/fpf/skills/actualize/SKILL.md` | Вложенный навык |
| `plugins/fpf/skills/decay/SKILL.md` | Вложенный навык |
| `plugins/fpf/skills/propose-hypotheses/SKILL.md` | Вложенный навык |
| `plugins/fpf/skills/query/SKILL.md` | Вложенный навык |
| `plugins/fpf/skills/reset/SKILL.md` | Вложенный навык |
| `plugins/fpf/skills/status/SKILL.md` | Вложенный навык |
| `plugins/git/skills/analyze-issue/SKILL.md` | Вложенный навык |
| `plugins/git/skills/attach-review-to-pr/SKILL.md` | Вложенный навык |
| `plugins/git/skills/commit/SKILL.md` | Вложенный навык |
| `plugins/git/skills/create-pr/SKILL.md` | Вложенный навык |
| `plugins/git/skills/git-notes/SKILL.md` | Вложенный навык |
| `plugins/git/skills/git-worktrees/SKILL.md` | Вложенный навык |
| `plugins/git/skills/load-issues/SKILL.md` | Вложенный навык |
| `plugins/kaizen/skills/analyse-problem/SKILL.md` | Вложенный навык |
| `plugins/kaizen/skills/analyse/SKILL.md` | Вложенный навык |
| `plugins/kaizen/skills/cause-and-effect/SKILL.md` | Вложенный навык |
| `plugins/kaizen/skills/kaizen/SKILL.md` | Вложенный навык |
| `plugins/kaizen/skills/plan-do-check-act/SKILL.md` | Вложенный навык |
| `plugins/kaizen/skills/root-cause-tracing/SKILL.md` | Вложенный навык |
| `plugins/kaizen/skills/why/SKILL.md` | Вложенный навык |
| `plugins/mcp/skills/build-mcp/SKILL.md` | Вложенный навык |
| `plugins/mcp/skills/setup-arxiv-mcp/SKILL.md` | Вложенный навык |
| `plugins/mcp/skills/setup-codemap-cli/SKILL.md` | Вложенный навык |
| `plugins/mcp/skills/setup-context7-mcp/SKILL.md` | Вложенный навык |
| `plugins/mcp/skills/setup-serena-mcp/SKILL.md` | Вложенный навык |
| `plugins/reflexion/skills/critique/SKILL.md` | Вложенный навык |
| `plugins/reflexion/skills/memorize/SKILL.md` | Вложенный навык |
| `plugins/reflexion/skills/reflect/SKILL.md` | Вложенный навык |
| `plugins/review/skills/review-local-changes/SKILL.md` | Вложенный навык |
| `plugins/review/skills/review-pr/SKILL.md` | Вложенный навык |
| `plugins/sadd/skills/do-and-judge/SKILL.md` | Вложенный навык |
| `plugins/sadd/skills/do-competitively/SKILL.md` | Вложенный навык |
| `plugins/sadd/skills/do-in-parallel/SKILL.md` | Вложенный навык |
| `plugins/sadd/skills/do-in-steps/SKILL.md` | Вложенный навык |
| `plugins/sadd/skills/judge-with-debate/SKILL.md` | Вложенный навык |
| `plugins/sadd/skills/judge/SKILL.md` | Вложенный навык |
| `plugins/sadd/skills/launch-sub-agent/SKILL.md` | Вложенный навык |
| `plugins/sadd/skills/multi-agent-patterns/SKILL.md` | Вложенный навык |
| `plugins/sadd/skills/subagent-driven-development/SKILL.md` | Вложенный навык |
| `plugins/sadd/skills/tree-of-thoughts/SKILL.md` | Вложенный навык |
| `plugins/sdd/skills/add-task/SKILL.md` | Вложенный навык |
| `plugins/sdd/skills/brainstorm/SKILL.md` | Вложенный навык |
| `plugins/sdd/skills/create-ideas/SKILL.md` | Вложенный навык |
| `plugins/sdd/skills/implement-task/SKILL.md` | Вложенный навык |
| `plugins/sdd/skills/plan-task/SKILL.md` | Вложенный навык |
| `plugins/tdd/skills/fix-tests/SKILL.md` | Вложенный навык |
| `plugins/tdd/skills/test-driven-development/SKILL.md` | Вложенный навык |
| `plugins/tdd/skills/write-tests/SKILL.md` | Вложенный навык |
