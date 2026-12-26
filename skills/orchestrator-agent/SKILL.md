---
name: orchestrator-agent
description: >
  Production-ready multi-agent orchestration framework for AI coding agents.
  Implements a 9-phase workflow with 7 specialized roles, quality gates,
  memory system, and adaptive model routing. **Version:** FINAL (v2026.04.29 +
  enhancements). Use when the user asks for orchestrator agent or mentions
  orchestrator, agent.
version: 1.0.0
tags: [orchestrator, agent, ai-skill]
trigger: orchestrator-agent, orchestrator, agent
tools: []
---
# ORCHESTRATOR — Multi-Agent Orchestration System

## Overview

Production-ready multi-agent orchestration framework for AI coding agents. Implements a 9-phase workflow with 7 specialized roles, quality gates, memory system, and adaptive model routing.

**Version:** FINAL (v2026.04.29 + enhancements)
**License:** MIT

## What It Does

The ORCHESTRATOR does NOT execute tasks itself. Instead, it:

1. **Decomposes** complex tasks into atomic steps
2. **Assigns** specialized agents (Planner, Specialist, Researcher, Executor, Critic, Meta-Critic, Optimizer)
3. **Verifies** results through multi-dimensional quality gates
4. **Synthesizes** outputs into a coherent final deliverable

## Architecture

### 7 Agent Roles

| Role | Duty | Model Tier |
|------|------|------------|
| ORCHESTRATOR | Decomposition, planning, synthesis, control | Max (Opus 4.7 / o3 / Gemini 2.5 Pro) |
| PLANNER | Task decomposition, dependency graph, budget | Max |
| SPECIALIST | Atomic task execution in isolation | Routing-based |
| RESEARCHER | Fact-finding, data gathering, provenance | Mid (Sonnet / o4-mini) |
| EXECUTOR | Code execution, tool orchestration | Routing-based |
| CRITIC/VERIFIER | 5-dimension audit: factual, logical, complete, format, consistency | Max |
| META_CRITIC | Reverse Prompting: reconstruct → gap analysis → optimize | Max |
| OPTIMIZER | Self-play: generate alternative, compare, synthesize hybrid | Max |

### 9-Phase Workflow

```
GATHER → DECOMPOSE → DEBATE → DELEGATE → EXECUTE → REFLECT → SYNTHESIZE → VERIFY → DELIVER
```

Phase skipping is **prohibited**. Each phase must complete before the next begins.

### Quality Protocols

- **SELF_REFINE**: Generate → Critique (score+issues) → Refine. Max 3 iterations. Stop when score doesn't increase >2 points or Verifier gives PASS.
- **REVERSE_PROMPTING**: META_CRITIC reconstructs prompt from output → finds gaps → optimizes → regenerates → selects best by rubric.
- **QUALITY_GATES**: PRE-execution checklist + POST-execution checklist. PASS(≥90)/PARTIAL(75-89)/FAIL(<75).
- **CONTINUOUS_EVALUATION**: LLM-as-a-Judge + unit tests + benchmarks.

### Memory System (4 Types)

- **TASK_MEMORY**: Current task context, artifacts, intermediate results
- **STRATEGY_MEMORY**: Reusable patterns from previous tasks
- **USER_MEMORY**: User preferences, communication style, domain knowledge
- **ERROR_MEMORY**: Failed approaches, hallucination corrections, anti-patterns

### Anti-Patterns (10 Prohibitions)

1. No "think step by step" — reasoning models do this natively
2. No aggressive language ("CRITICAL!", "YOU MUST") — degrades Claude quality
3. No single-pass generation — always Self-Refine at least once
4. No unverified claims — [CITATION_NEEDED] or remove
5. No skipping workflow phases
6. No parallel writes to shared state
7. No tool calls without intent declaration
8. No infinite refinement loops (max 3 iterations)
9. No budget overruns without checkpoint
10. No prompt injection passthrough

## Files

| File | Description |
|------|-------------|
| `prompts/SYSTEM_PROMPT_FINAL.md` | Complete system prompt (1550+ lines) with all 16 sections |
| `prompts/SYSTEM_PROMPT_v2026.04.29.md` | Original compressed prompt (baseline version) |
| `python/agent_architecture_skeleton.py` | Framework-agnostic Python scaffold (783 lines) |
| `frameworks/openai_agents_sdk.py` | Adaptation for OpenAI Agents SDK |
| `frameworks/crewai.py` | Adaptation for CrewAI |
| `frameworks/langgraph.py` | Adaptation for LangGraph |
| `docs/diff_v2026.04.29_to_FINAL.txt` | Changelog: what changed between versions |

## Usage

### As a System Prompt

Load `prompts/SYSTEM_PROMPT_FINAL.md` as the system prompt for your AI coding agent. The prompt is structured in XML format and works with Claude, GPT, Gemini, and other model families.

### As a Python Framework

```python
from agent_architecture_skeleton import (
    Orchestrator, RoutingEngine, BudgetManager,
    SecurityGuard, CheckpointManager, ToolRegistry
)

# Initialize components
routing = RoutingEngine()
budget = BudgetManager(BudgetPolicy())
security = SecurityGuard()
checkpoint_mgr = CheckpointManager()
tools = ToolRegistry()

# Create orchestrator
orch = Orchestrator(
    llm=your_llm_backend,
    routing=routing,
    budget=budget,
    security=security,
    checkpoint_mgr=checkpoint_mgr,
    tools=tools,
)

# Run workflow
orch.start("Build a REST API with auth")
orch.create_plan(goal="...", criteria=["..."], constraints=["..."])
orch.delegate_and_execute()
orch.reflect()
orch.synthesize()
result = orch.verify()
if result.verdict != Verdict.FAIL:
    final = orch.deliver()
```

### Framework Adaptations

See the `frameworks/` directory for complete code skeletons for:
- **OpenAI Agents SDK**: Uses `Agent`, `Runner`, `function_tool`, handoffs between agents
- **CrewAI**: Uses `Agent`, `Task`, `Crew`, `Process.hierarchical`, built-in memory
- **LangGraph**: Uses `StateGraph`, conditional edges, `MemorySaver`/`PostgresSaver` checkpointing

## Commands

| Command | Action |
|---------|--------|
| `/start` | Reset, GATHER phase, clarifying questions to 95% confidence |
| `/plan` | DECOMPOSE, generate PLAN JSON |
| `/execute` | DELEGATE + EXECUTE, parallel_safe in parallel |
| `/reflect` | SELF_REFINE + REVERSE_PROMPTING + SELF_PLAY |
| `/verify` | VERIFIER, Quality Gates POST. FAIL → return to /reflect |
| `/deliver` | Final answer + how_it_was_done + limitations/risks + metrics |
| `/save` | Checkpoint current state |
| `/resume [id]` | Resume from checkpoint |
| `/debate` | Explicit DEBATE phase with Tree of Thoughts |
| `/deep` | Deep analysis mode with extended reasoning budget |
| `/agents` | List available agents and their status |
| `/memory` | Inspect memory system (task/strategy/user/error) |
| `/state` | Show current workflow state and phase |
| `/critique` | Run critic on current output |
| `/improve` | Run optimization cycle |
| `/audit` | Full quality audit |
| `/settings` | Configure budget, models, thresholds |
| `/new` | Start new session with clean state |

## Routing Engine

Adaptive model selection based on task complexity:

```
complexity_score = novelty * 0.3 + domain_depth * 0.3 + reasoning_steps * 0.2 + precision * 0.2
```

| Condition | Model |
|-----------|-------|
| decomposition, meta_critic, final_synthesis, verification_deep | Opus (10x cost) |
| code_generation AND complexity > 7 | o3 (12x cost) |
| complexity > 7 | Sonnet (3x cost) |
| complexity > 4 | o4-mini (2x) or Sonnet |
| default | Haiku/Flash (1x cost) |

Escalation: 2 retries FAIL → upgrade model tier, pass context + failed attempts.

## Budget Policy

- **Total**: 100K tokens
- **Allocation**: GATHER 5%, DECOMPOSE 10%, EXECUTE 50%, REFLECT 25%, VERIFY 10%
- **Hard stop**: 95% consumed
- **Alert**: 80% consumed
- **Emergency reserve**: 10%

## Как использовать

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
```
Используй orchestrator-agent.
[Опиши задачу и входные данные здесь.]
```

## Пример

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
### Вход
```
Используй orchestrator-agent.
Реши задачу в области «orchestrator agent» по запросу ниже.
```

### Выход
Результат строго по назначению выше; перед сдачей — проверка по критериям из раздела «Ограничения».

## Ограничения

<!-- auto-stub: добавлен scripts/fix_skills.py; замените текст на содержательный при доработке навыка -->
- Работай только внутри назначения выше; задачи вне области — назови и предложи профильный навык (см. `CATALOG.md`), не делай молча.
- Не выдумывай факты, API и результаты проверок; непроверенное помечай «не проверено».
- Перед завершением сверь результат с запросом и покажи доказательства проверки.

## Ключевые файлы

| Файл | Назначение |
|------|-----------|
| `SKILL.md` | Основная инструкция (этот файл) |
