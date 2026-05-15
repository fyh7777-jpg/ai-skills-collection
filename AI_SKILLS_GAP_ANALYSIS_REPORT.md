# AI Skills Gap Analysis Report — 2025/2026

**Date**: June 2026  
**Purpose**: Identify missing capabilities from a 117-skill AI agent collection based on web research across 10 trending domains.  
**Existing Collection**: ~300+ SKILL.md files across 50+ skill packages (marketing, PM, dev, design, etc.)

---

## Executive Summary

After 15 parallel web searches analyzing the 2025-2026 AI skills landscape, I identified **30 high-value additions** organized into **10 categories** that are missing or underrepresented in the current collection. The biggest gaps are in **agent safety/guardrails** (zero coverage), **persistent memory systems**, **MCP server integrations**, and **agent evaluation/benchmarking**.

---

## Priority TIER 1: Critical Gaps (Add First)

### 1. Agent Safety & Guardrails

The existing collection has **zero** security/safety skills. With California SB 243/AB 489 mandating AI guardrails in 2026 and EU AI Act compliance deadlines, this is the #1 gap.

| # | Skill Name | What It Does | GitHub URL | Why It's Valuable |
|---|-----------|-------------|------------|-------------------|
| 1.1 | **agent-security-scanner** | Pre-install security scanning for AI agent skills (check for prompt injection, data exfiltration, poisoned deps) | https://github.com/darfaz/clawmoat | Runtime security layer for agents; zero-dependency, MIT license; already referenced by LangChain community |
| 1.2 | **skill-vetter** | Multi-scanner security gate for skills before installation | https://github.com/app-incubator-xyz/skill-vetter | Checks for suspicious patterns, permission scope, dangerous tool access before any skill install |
| 1.3 | **ai-guardrails** | Add I/O guardrails to agent responses (PII filtering, content safety, output validation) | https://github.com/guardrails-ai/guardrails | Python framework for reliable AI apps; runs Input/Output Guards; production-grade validation |
| 1.4 | **pydantic-ai-guardrails** | Type-safe guardrails using Pydantic patterns | https://github.com/jagreehal/pydantic-ai-guardrails | Production-grade safety/compliance without custom validation logic |
| 1.5 | **agent-compliance** | EU AI Act, California SB 243 compliance checks for AI agents | — (build new) | Regulatory compliance is now a gating procurement step; 40% of enterprise apps will include agents by end of 2026 |

### 2. Persistent Memory Systems

The collection has basic `memorize`/`reflect` in context-engineering-kit but no dedicated memory infrastructure skills.

| # | Skill Name | What It Does | GitHub URL | Why It's Valuable |
|---|-----------|-------------|------------|-------------------|
| 2.1 | **mem0-memory** | Universal memory layer for AI agents with graph-based entity relationships | https://github.com/mem0ai/mem0 | Most popular open-source memory layer; persistent context across sessions; graph memory for entity tracking |
| 2.2 | **letta-agents** | Stateful agents with continual learning and advanced memory | https://github.com/letta-ai/letta | Model-agnostic; supports skills/subagents; bundles pre-built memory skills; full agent platform |
| 2.3 | **zep-context** | Context engineering & agent memory via unified context graph | https://www.getzep.com | Connects data sources, builds user context graph, delivers assembled context to agents |
| 2.4 | **agent-memory-local** | Lightweight local persistent memory (no server/API key required) | https://github.com/LuizEduPP/Rememb | Fills the gap for agents that just need to "remember your project" without cloud dependencies |

### 3. Agent Evaluation & Benchmarking

Only a basic `agent-evaluation` skill exists. The 2026 landscape demands trajectory-level evaluation, not just final-output quality.

| # | Skill Name | What It Does | GitHub URL | Why It's Valuable |
|---|-----------|-------------|------------|-------------------|
| 3.1 | **agent-benchmark-runner** | Run SWE-bench, HumanEval, and agentic coding benchmarks against agent outputs | https://www.swebench.com | SWE-bench is the gold standard; Claude Opus 4.7 at 87.6%; needed to validate skill quality |
| 3.2 | **instructor-evals** | Structured output quality evaluation using Pydantic/Instructor | https://github.com/instructor-ai/evals | Test extraction/reasoning quality across different LLM clients |
| 3.3 | **pydantic-ai-evals** | Agent evaluation with Pydantic's built-in eval system | https://github.com/pydantic/pydantic-ai | Type-safe evals with replayable datasets; production dashboards |
| 3.4 | **agent-trace-analyzer** | Step-level trajectory analysis for agent debugging | — (build new) | Agents evaluated only on final output pass 20-40% more tests than full trajectory evals |

---

## Priority TIER 2: High-Value Gaps (Add Next)

### 4. MCP Server Integrations

The collection has basic MCP setup skills (setup-serena-mcp, setup-codemap-cli, setup-context7-mcp) but is missing the most popular MCP servers that 97M+ downloads indicate are essential.

| # | Skill Name | What It Does | GitHub URL | Why It's Valuable |
|---|-----------|-------------|------------|-------------------|
| 4.1 | **mcp-server-registry** | Browse, install, and manage MCP servers from a curated catalog | https://github.com/modelcontextprotocol/servers | Official Anthropic MCP server collection; the "npm of AI tools" |
| 4.2 | **mcp-github** | GitHub integration via MCP (issues, PRs, code search, actions) | https://github.com/modelcontextprotocol/servers | Official GitHub MCP; full API access; essential for coding agents |
| 4.3 | **mcp-browser** | Browser automation via MCP (navigate, click, screenshot, scrape) | https://github.com/browser-use/browser-use | Make websites accessible for AI agents; 24/7 Claude agent capability |
| 4.4 | **mcp-firecrawl** | Web scraping + structured data extraction via MCP | https://github.com/mendableai/firecrawl | Top-rated MCP server; converts any URL to clean markdown |
| 4.5 | **mcp-exa** | AI-powered semantic web search via MCP | https://github.com/exa-labs | Neural search engine; understands intent, not just keywords |
| 4.6 | **mcp-arxiv** | Academic paper search and retrieval (already exists but could be expanded) | existing | Good foundation — expand with full-text retrieval, citation graph |
| 4.7 | **mcp-slack** | Slack workspace integration via MCP | https://github.com/modelcontextprotocol/servers | Real-time messaging, channel management, search |
| 4.8 | **mcp-taskade** | Workspace/project management via MCP | https://www.taskade.com/blog/mcp-servers | Top-rated for workspace integration in 2026 |

### 5. Agent Lifecycle Hooks

The collection has `create-hook` in context-engineering-kit but lacks concrete, production-ready hook implementations for the 18+ lifecycle events Claude Code supports.

| # | Skill Name | What It Does | GitHub URL | Why It's Valuable |
|---|-----------|-------------|------------|-------------------|
| 5.1 | **hooks-automation** | Pre-built hooks for session start, post-compaction, pre-response, post-tool-use | — (build new, ref: https://www.mindstudio.ai/blog/claude-code-hooks-18-lifecycle-events-most-users-never-touched-how-to-use-them) | Claude Code has 18+ lifecycle hooks; most users ignore them; hooks achieve ~95% reliability improvement |
| 5.2 | **hooks-security** | Pre-tool-use and post-response hooks for security enforcement | — (build new) | Intercept dangerous tool calls before execution; validate outputs |
| 5.3 | **hooks-quality** | Auto-lint, auto-test, auto-format on post-edit hooks | — (build new) | Mechanical quality enforcement at every step without manual intervention |
| 5.4 | **agent-lifecycle-hooks** | Framework for defining automated behaviors at specific agent execution points | https://mcpmarket.com/tools/skills/agent-lifecycle-hooks-1 | Reference implementation on MCP Market; complete lifecycle framework |

### 6. Browser & Computer Use Agents

The collection has `playwright-skill` for testing, but no autonomous browser/computer-use agent skill.

| # | Skill Name | What It Does | GitHub URL | Why It's Valuable |
|---|-----------|-------------|------------|-------------------|
| 6.1 | **browser-use-agent** | Autonomous web browsing: navigate forms, scrape data, fill inputs, click elements | https://github.com/browser-use/browser-use | Most popular open-source browser agent; makes any website accessible to AI |
| 6.2 | **gui-agent** | Interact with desktop GUIs (click buttons, read screens, type text) | https://github.com/supernalintelligence/Awesome-Gui-Agents | Curated list of GUI agents; OS-level computer use; ACL 2025 Oral paper reference |
| 6.3 | **computer-use-agent** | Full computer-use automation (screenshots → reasoning → mouse/keyboard actions) | https://openai.com/index/computer-using-agent | OpenAI's CUA combines vision + RL; powers Operator; the future of agentic automation |

### 7. Advanced Multimodal Skills

The collection has ASR (speech-to-text) and some image capabilities, but is missing video understanding, audio analysis, and cross-modal reasoning.

| # | Skill Name | What It Does | GitHub URL | Why It's Valuable |
|---|-----------|-------------|------------|-------------------|
| 7.1 | **video-understand** | Analyze video content: scene descriptions, temporal sequences, action recognition | — (partially exists as skill) | Video is the largest untapped data modality for agents |
| 7.2 | **audio-analysis** | Beyond ASR: speaker diarization, emotion detection, audio event classification | — (build new) | Enterprise need: meeting analysis, call center QA, podcast indexing |
| 7.3 | **cross-modal-reasoning** | Chain reasoning across text, image, video, and audio in single workflow | — (build new) | GPT-5.4 and Gemini 2.5 support native cross-modal; agents need to leverage this |
| 7.4 | **document-ocr** | Extract structured data from scanned documents, receipts, invoices, forms | — (build new) | Combines vision + text understanding; enterprise document automation |

---

## Priority TIER 3: Valuable Additions (Fill Gaps)

### 8. Agent Orchestration Frameworks

The collection has SADD multi-agent patterns but no dedicated framework integration skills.

| # | Skill Name | What It Does | GitHub URL | Why It's Valuable |
|---|-----------|-------------|------------|-------------------|
| 8.1 | **agno-agent-platform** | Build, run, and manage agent platforms with tracing, scheduling, RBAC | https://github.com/agno-agi/agno | SDK for production agent platforms; model-agnostic; hot in 2026 |
| 8.2 | **crewai-orchestrator** | Multi-agent collaboration via role-playing crews and tasks | https://github.com/crewaiinc/crewAI | Lean, lightning-fast, rewritten from scratch (no LangChain dependency) |
| 8.3 | **langgraph-workflows** | Complex branching agent workflows with state management | https://github.com/langchain-ai/langgraph | Surpassed CrewAI in GitHub stars in 2026; graph-based architecture maps to enterprise use cases |
| 8.4 | **phidata-multimodal** | Multi-modal agents with memory, knowledge, tools, and reasoning | https://github.com/agno-agi/phidata | Framework for building complete multi-modal agents |
| 8.5 | **openai-agents-sdk** | Fast prototyping with OpenAI's official Agents SDK | https://github.com/openai/openai-agents-python | Official SDK; fastest path from prototype to production |

### 9. DevOps & Infrastructure

| # | Skill Name | What It Does | GitHub URL | Why It's Valuable |
|---|-----------|-------------|------------|-------------------|
| 9.1 | **docker-compose** | Generate, validate, and debug docker-compose configurations | — (build new) | Missing from collection; every developer needs container orchestration |
| 9.2 | **kubernetes-manifests** | Generate and manage K8s deployments, services, ingress | — (build new) | Enterprise standard for agent deployment |
| 9.3 | **ci-cd-pipeline** | Generate GitHub Actions / GitLab CI pipelines from project context | — (build new) | Automate the automation; agents should build their own CI/CD |
| 9.4 | **api-design** | Design REST/GraphQL APIs with OpenAPI specs | — (build new) | No API development skill exists in the collection |
| 9.5 | **database-migrations** | Generate and manage schema migrations across SQL databases | — (build new) | Agents working with postgres/mysql (existing skills) need migration support |

### 10. Data & Analytics

| # | Skill Name | What It Does | GitHub URL | Why It's Valuable |
|---|-----------|-------------|------------|-------------------|
| 10.1 | **data-pipeline** | Build ETL/data pipelines with Airflow, dbt, or similar | — (build new) | No data engineering skill exists; bridges gap between db skills and analytics |
| 10.2 | **log-analysis** | Analyze application logs, detect anomalies, correlate events | — (build new) | Essential for debugging and monitoring agent behavior |
| 10.3 | **agent-observability** | Distributed tracing, logging, and monitoring for AI agent pipelines | — (build new) | Production agents need the same observability as microservices |
| 10.4 | **a-b-test-framework** | Statistical analysis and experiment design for A/B tests | — (build new) | Collection has ab-testing-analysis but no experiment design/implementation |
| 10.5 | **data-visualization** | Automated chart/dashboard generation from data (beyond existing charts skill) | — (build new) | Expand existing charts skill with auto-detection and smart defaults |

---

## Reference Repositories for Ongoing Monitoring

| Repo | URL | Why Watch |
|------|-----|-----------|
| awesome-mcp-servers | https://github.com/punkpeye/awesome-mcp-servers | Curated MCP server list — grow MCP integration skills from here |
| awesome-claude-skills (Composio) | https://github.com/ComposioHQ/awesome-claude-skills | 1000+ production-ready Claude skills — largest curated list |
| awesome-claude-skills (Chat2AnyLLM) | https://github.com/Chat2AnyLLM/awesome-claude-skills | 9918 total skills tracked — meta-catalog |
| awesome-ai-agents-2026 | https://github.com/caramaschiHG/awesome-ai-agents-2026 | 300+ resources, 20+ categories, updated monthly |
| awesome-ai-agents-2026 (Zijian-Ni) | https://github.com/Zijian-Ni/awesome-ai-agents-2026 | Another comprehensive list with different curation |
| MCP Market | https://mcpmarket.com | Marketplace for MCP servers and skills |
| awesome-skills.com | https://awesome-skills.com | 152+ curated skills for Claude Code |
| claude-skills.info | https://claudeskills.info | Reviewed and refreshed skill collection |
| Anthropic Skills Docs | https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview | Official Agent Skills documentation |
| VS Code Agent Skills | https://code.visualstudio.com/docs/copilot/customization/agent-skills | Open standard now supported by GitHub Copilot too |
| MCP Roadmap 2026 | https://thenewstack.io/model-context-protocol-roadmap-2026 | MCP's growing pains and 2026 priorities |
| Browser Use | https://github.com/browser-use/browser-use | Leading browser automation agent |
| Awesome GUI Agents | https://github.com/supernalintelligence/Awesome-Gui-Agents | Curated GUI/computer-use agent list |
| SWE-bench | https://www.swebench.com | Gold standard benchmark for coding agents |
| Stanford HAI 2026 Report | https://hai.stanford.edu/ai-index/2026-ai-index-report/technical-performance | Authoritative annual AI benchmark report |

---

## Key Trends Informing These Recommendations

1. **MCP is dominant**: 97M downloads; the "USB-C for AI" — every skill collection needs MCP integration skills
2. **Safety is non-negotiable**: California SB 243, EU AI Act compliance deadlines in 2026 make guardrails mandatory
3. **Memory is the differentiator**: Context windows are big but don't persist — dedicated memory layers (mem0, letta, zep) are table stakes
4. **Evaluation must go deeper**: Final-output evals miss 20-40% of agent regressions; trajectory-level evaluation is required
5. **Multi-modal is mainstream**: GPT-5.4, Gemini 2.5 natively handle text/image/video/audio — skills must leverage this
6. **Hooks are the new middleware**: Claude Code's 18 lifecycle events + Cursor's hooks system = programmatic control layer
7. **Agent harnesses are 2026's framework wars**: Agno, CrewAI, LangGraph, phidata competing to be the "Kubernetes of agents"
8. **SKILL.md is becoming an open standard**: VS Code Copilot now supports it alongside Claude Code — cross-platform skills are the future

---

## Integration Strategy for the Existing 117-Skill Collection

1. **Week 1**: Add Tier 1 safety/guardrails skills (critical gap, zero existing coverage)
2. **Week 2**: Add Tier 1 memory and evaluation skills
3. **Week 3**: Add MCP server integration skills (leverage existing MCP setup skills as foundation)
4. **Week 4**: Add hooks automation and browser agent skills
5. **Week 5+**: Fill in Tier 3 gaps based on usage patterns

Each new skill should follow the existing SKILL.md pattern and be placed in the appropriate skill package. For skills that wrap external tools (mem0, browser-use, etc.), create thin integration skills with clear setup instructions.
