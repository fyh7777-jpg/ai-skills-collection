---
name: ai-skills-collection
description: 136 top-level AI agent skills (687 SKILL.md including nested) for chat.a.ai, Claude Code, Cursor, Windsurf and compatible platforms. Use when selecting a skill for a task, developing with skill methodology, multi-agent orchestration, code review, or spec-driven development. Start at START_HERE.md and route with scripts/route.py.
version: 3.0.0
author: fyh7777-jpg
license: MIT
tags: [ai-agent, skills, claude-code, cursor, multi-agent, orchestration, quality-gates, workflows]
trigger: agent development, skill selection, multi-agent orchestration, code review, spec-driven development, выбрать навык, подобрать скилл
tools: [z-ai-web-dev-sdk, playwright, mcp-servers]
repository: https://github.com/fyh7777-jpg/ai-skills-collection
spec_version: "https://agentskills.io/specification"
platforms: [chat.a.ai, claude-code, cline, cursor, windsurf, roo-code, kilo-code, codex, gemini-cli, jetbrains]
---

# AI Skills Collection

> **136 top-level skills** (87 leaf · 47 bundle · 2 submodule; 687 `SKILL.md` total) in a unified development system with multi-agent orchestration, quality gates, and ready-to-use workflows.
> Compatible with **chat.a.ai**, Claude Code, Cursor, Windsurf, Cline, Gemini CLI, JetBrains and any SKILL.md-compliant platform.

## Entry point (token-minimal)

```bash
python3 scripts/route.py "<task>"   # -> top-5 candidate SKILL.md paths, read only the first match
```

Then read exactly one `skills/<name>/SKILL.md` (bundles: one nested file from its index table). Full decision table: `START_HERE.md`. Do not preload `DEVELOPMENT.md`/`WORKFLOWS.md`/`CATALOG.md`.

## Reference map

| Document | Purpose |
|----------|---------|
| `START_HERE.md` | 60-second entry: protocol + decision table |
| `AGENTS.md` / `CLAUDE.md` | Thin auto-loaded routers |
| `CATALOG.md` / `catalog.json` | Generated skill index (do not edit by hand) |
| `DEVELOPMENT.md` | Master logic: architecture, quality gates, pipelines |
| `WORKFLOWS.md` | 10 ready-to-use scenario recipes |
| `CONTRIBUTING.md` | How to add new skills (MUST template) |
| `scripts/README.md` | Maintenance commands |

## Master Workflow

```
GATHER → DECOMPOSE → DEBATE → DELEGATE → EXECUTE → REFLECT → SYNTHESIZE → VERIFY → DELIVER
```

## 5 Quality Gates

1. **Pre-Development** — `grill-lite`/`grill-me`, `last30days`, `spec-kit`
2. **Pre-Commit** — `superpowers`, Self-Refine
3. **Pre-Merge** — `coderabbit-skills`, `playwright-skill`, `clawmoat`
4. **Pre-Deploy** — `skill-vetter`, `app-store-preflight`
5. **Post-Delivery** — `handoff`, `mem0`

## Categories (136 top-level across 10 categories)

| Category | Count | Examples |
|----------|-------|----------|
| Coding & Development | 30 | fullstack-dev, angular-skills, terraform-skill |
| Research & Analysis | 14 | last30days, web-search, finance |
| Quality & Security | 7 | playwright-skill, clawmoat, skill-vetter |
| PM & Strategy | 8 | orchestrator-agent, pm-skills-digidai, charlie-cfo |
| Content & Writing | 9 | beautiful-prose, blog-writer, translate-book |
| Documents & Visualization | 10 | docx, pdf, ppt, xlsx, charts |
| Marketing & Communication | 15 | claude-seo, email-marketing-bible, postiz-agent |
| Media & Generation | 10 | image-generation, video-generation, asr, tts |
| Meta-skills | 20 | superpowers, grill-lite, handoff, skill-creator |
| Infrastructure & Integrations | 6 | mem0, mcp-servers, browser-use, agno-framework |

`spec-kit` and `agency-agents` are git submodules (uninitialized until `git submodule update --init`).

See `START_HERE.md` for task routing and `DEVELOPMENT.md` for complete architecture.
