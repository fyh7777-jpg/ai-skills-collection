---
name: onelife-gamedev
description: Godot-first engineering skill for OneLife, a turn-based hex tactics game moving to online multiplayer. Use for gameplay rules, mechanics, GDScript, networking, visibility, map generation, tests, reviews, browser delivery, and project handoffs.
---

# OneLife Game Development

## Product direction

- Current product direction: OneLife Online, with FFA4 as the first competitive mode and PC + mobile browser as target platforms.
- Godot is the target game runtime. HTML prototypes are historical references for rules, UX, art, and behavior comparison; do not treat them as the new runtime.
- Product direction is not evidence of implementation readiness. Distinguish prototype, mechanics candidate, online candidate, CI-tested build, and human-playtested build.

## Repository and revision selection

Never assume that a repository's default branch is the canonical runtime.

1. Read the current owner-approved project handoff / task record.
2. Identify the exact repository, branch, base SHA, and HEAD SHA for the task.
3. Confirm the selected branch exists and compare it with the default branch.
4. Identify whether the task concerns gameplay mechanics, online server/client, website, historical HTML reference, or agent tooling.
5. If two repositories or branches contain different parts of the system, keep them separate until a documented integration plan exists.

The public `OneLife` repository may contain historical HTML, assets, documentation, and older prototypes. A separate Godot runtime or online prototype may exist. The current owner-approved handoff is the authority for selecting the exact source. Never hard-code a branch such as `main` or `web-mvp` as the universal development base.

## Rules and product correctness

- Read the current gameplay canon and owner decisions before changing mechanics.
- If code and approved rules conflict, do not silently change the rules to match the implementation.
- If the rule is ambiguous, write down the ambiguity and ask one focused question.
- Treat each game mode as a separately scoped product contract. Do not add 2×2, FFA3, shop, 3D, or other deferred scope without explicit approval.
- Keep deterministic seeds, rule versions, server-authoritative commands/events, and reproducible match logs where the architecture supports them.

## Engineering workflow

### 1. Specify

Write the goal, non-goals, constraints, dependencies, unknowns, and acceptance criteria. For a complex design, use a short grilling/interview before implementation. Do not interrogate the user for facts already available in project records.

### 2. Isolate

Create a task branch from the exact approved SHA. Keep one bounded purpose per PR. Never push directly to protected/default branches, merge, deploy, or rewrite shared history without explicit approval.

### 3. Test first

For behavior changes:
1. Add a focused regression test.
2. Run it on the unmodified baseline and observe the expected failure.
3. Implement the smallest change.
4. Run the focused test and relevant regression suite.
5. Run the complete suite when the environment supports it.

### 4. Verify

Record exact repository, branch, SHA, engine version, platform, command, exit code, test count, warnings, logs, and artifacts. A local test, cloud test outside GitHub Actions, GitHub Actions CI, and human playtest are different evidence classes. Never call one by another name.

### 5. Review

Use an independent read-only review for mechanics, network, persistence, or security changes. Report P0/P1/P2 findings and verify both specification compliance and code quality. The author does not self-approve.

### 6. Handoff

Update the project's existing decision log, task tracker, known-issues list, and current handoff. Preserve historical evidence; do not rewrite old results as if they were run on a newer SHA.

## Godot and online security gates

Before exposing a server to public traffic, verify at minimum:

- explicit bind/ingress policy, TLS/WSS, and Origin policy;
- mandatory monotonic sequence validation;
- limits for peer count, message size, queues, and per-tick packet processing;
- rate limiting and malformed-message handling;
- session/reconnect TTL and atomic lifecycle behavior;
- server-side per-player state projection with tests proving hidden coordinates are not leaked;
- match result persistence and recovery after process restart.

Client-side fog of war is not server-side privacy. If a server sends every unit coordinate to every player, hiding enemy units in the UI does not prevent information leakage.

## Selective use of external agent skills

- **Matt Pocock / Grill:** use grilling to expose ambiguous requirements and trade-offs before implementation. If a skill relies on a host-specific `Skill` tool, adapt the interview manually instead of assuming it works in every agent.
- **Superpowers:** use the relevant parts—brainstorming, writing-plans, TDD, systematic-debugging, verification-before-completion, and code review. Do not force the full workflow onto simple read-only or one-line tasks.
- **Ponytail:** adopt the minimal-diff and complexity-control principles. Do not enable always-on lifecycle hooks or subagent injection until their code, side effects, and host permissions have been reviewed.
- **skills.sh:** treat it as a skill discovery and installation mechanism, not as an agent runtime, permission grant, or cloud-compute service.

Read third-party skill files, scripts, hooks, and license before installation. Pin the source revision where possible. Do not run unknown installers automatically.

## Definition of done

- [ ] Correct repo, branch, and exact SHA confirmed.
- [ ] Current owner decision and gameplay canon checked.
- [ ] Acceptance criteria and non-goals written.
- [ ] Regression test added first for behavior changes.
- [ ] Minimal diff; no unrelated cleanup.
- [ ] Relevant tests pass with exit 0 and full-suite status stated.
- [ ] Security, malformed input, reconnect, and negative cases checked where relevant.
- [ ] Independent review completed.
- [ ] Handoff and task tracker updated.
- [ ] No merge, deploy, publication, or paid service without approval.
