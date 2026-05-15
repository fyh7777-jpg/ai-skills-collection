---
name: ai-skills-collection
description: 124 AI agent skills for chat.a.ai, Claude Code, Cursor, Windsurf and compatible platforms. Unified system with master development logic, quality gates, multi-agent orchestration, and ready-to-use workflows.
version: 2.0.0
author: fyh7777-jpg
license: MIT
tags: [ai-agent, skills, claude-code, cursor, multi-agent, orchestration, quality-gates, workflows]
trigger: agent development, skill selection, multi-agent orchestration, code review, spec-driven development
tools: [z-ai-web-dev-sdk, playwright, mcp-servers]
repository: https://github.com/fyh7777-jpg/ai-skills-collection
spec_version: "https://agentskills.io/specification"
platforms: [chat.a.ai, claude-code, cline, cursor, windsurf, roo-code, kilo-code, codex, gemini-cli, jetbrains]
---

# AI Skills Collection

> **124 AI agent skills** organized in a unified development system with multi-agent orchestration, quality gates, and ready-to-use workflows.
> Compatible with **chat.a.ai**, Claude Code, Cursor, Windsurf, Cline, Gemini CLI, JetBrains and any SKILL.md-compliant platform.

## Quick Reference

| Document | Purpose |
|----------|---------|
| `AGENTS.md` | Full skill catalog with descriptions and examples |
| `DEVELOPMENT.md` | Master logic: architecture, quality gates, pipelines |
| `WORKFLOWS.md` | 10 ready-to-use scenario recipes |
| `CLAUDE.md` | Agent instructions for chat.a.ai + Claude Code |
| `CONTRIBUTING.md` | How to add new skills |
| `catalog.json` | Machine-readable skill index |

## Architecture

```
ORCHESTRATOR (orchestrator-agent + superpowers)
├── SPECIFICATION: spec-kit, writing-plans, pm-skills, grill-me
├── CODING: fullstack-dev, angular-skills, terraform, coding-agent
├── QUALITY: playwright-skill, coderabbit-skills, humanizer, skill-vetter
├── AUXILIARY: charts, docx, pdf, xlsx, web-search, image-generation
└── INFRASTRUCTURE: handoff, mem0, mcp-servers, browser-use, clawmoat
```

## Master Workflow

```
GATHER → DECOMPOSE → DEBATE → DELEGATE → EXECUTE → REFLECT → SYNTHESIZE → VERIFY → DELIVER
```

## 5 Quality Gates

1. **Pre-Development** — `grill-me`, `last30days`, `spec-kit`
2. **Pre-Commit** — `superpowers`, Self-Refine
3. **Pre-Merge** — `coderabbit-skills`, `playwright-skill`, `clawmoat`
4. **Pre-Deploy** — `skill-vetter`, `app-store-preflight`
5. **Post-Delivery** — `handoff`, `mem0`

## Categories (124 skills across 12 categories)

| Category | Count | Examples |
|----------|-------|---------|
| Coding & Development | 30 | fullstack-dev, angular-skills, terraform-skill |
| Research & Analysis | 13 | last30days, aminer-academic-search, finance |
| Quality & Security | 9 | playwright-skill, coderabbit-skills, clawmoat |
| PM & Strategy | 8 | orchestrator-agent, pm-skills, charlie-cfo |
| Content & Writing | 9 | beautiful-prose, blog-writer, translate-book |
| Documents & Visualization | 8 | docx, pdf, ppt, xlsx, charts |
| Marketing & Communication | 15 | claude-seo, email-marketing-bible, postiz-agent |
| Media & Generation | 11 | image-generation, video-generation, ASR, TTS |
| Meta-skills & Infrastructure | 15 | superpowers, spec-kit, handoff, claude-memory |
| Infrastructure & Integrations | 6 | mem0, mcp-servers, browser-use, agno-framework |

See `AGENTS.md` for full catalog and `DEVELOPMENT.md` for complete architecture.
