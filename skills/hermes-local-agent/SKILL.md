---
name: hermes-local-agent
description: Local AI agent setup (Hermes), maximum amnesia / privacy modes, PC configuration for isolated neural net and site access. Use when configuring local agents, privacy, amnesia, offline-first AI tooling.
---

# Hermes Local Agent & Privacy

## Focus
- Local PC AI agent configuration (Hermes)
- Maximum amnesia / privacy for web + neural net access
- Isolated / offline-first tooling

## Goals
- Minimize data leakage
- Strong session isolation
- Configurable memory (or complete amnesia)
- Safe tool use on local machine

## Practices
1. Prefer local models and local tool execution when possible.
2. Clear or isolate memory between sensitive sessions.
3. Audit connected tools and MCP permissions.
4. Use skill-installer carefully — only trusted sources.
5. Combine with `memory-edit` and `mcp` skills.
