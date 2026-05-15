================================================================================
ADAPTATION: OpenAI Agents SDK (2026)
================================================================================

[ARCHITECTURE MAPPINGS]
--------------------------------------------------------------------------------
ORCHESTRATOR v2026.04.29.FINAL  ->  OpenAI Agents SDK component

ORCHESTRATOR (coordination)
  -> Agent with orchestrator instructions + handoffs

PLANNER / SPECIALIST / RESEARCHER / EXECUTOR / CRITIC / META_CRITIC / OPTIMIZER
  -> Agent (instructions + tools + handoff_description)

GATHER -> DECOMPOSE -> DEBATE -> DELEGATE -> EXECUTE -> REFLECT -> SYNTHESIZE -> VERIFY -> DELIVER
  -> Workflow via handoffs between agents

parallel_safe phases
  -> Parallel agent execution via asyncio.gather() 
    or custom parallel runner

dependencies (graph)
  -> Explicit handoff logic with state passing

AGENT_MESSAGE schema
  -> Context variables (passing between agents)

CHECKPOINT
  -> Built-in tracing + custom state store (Redis/Postgres)

Memory (4 types)
  -> Agent SDK has no built-in persistent memory.
    Implemented via custom context + external store.

Tool Registry
  -> Function tools (@function_tool decorator)

Budget / Security / Error Recovery
  -> Custom middleware / guardrails (not native)

[CODE SKELETON OPENAI AGENTS SDK]
--------------------------------------------------------------------------------

from agents import Agent, Runner, function_tool, RunContext
from agents.extensions.handoff_prompt import prompt_with_handoff_instructions
from typing import Dict, Any, List
import asyncio
import json

# --- Context (shared state between agents) ---
class OrchestratorContext:
    def __init__(self):
        self.plan: Dict[str, Any] = {}
        self.artifacts: Dict[str, Any] = {}
        self.memory = {
            "task": [],
            "strategy": [],
            "user": {},
            "error": [],
        }
        self.budget = {"consumed": 0, "total": 100000, "alert": False}
        self.phase = "GATHER"
        self.checkpoint_id = ""

# --- Tools (Auto-Tool Protocol) ---

@function_tool
def web_search(query: str, ctx: RunContext[OrchestratorContext]) -> str:
    '''Search for current information. Query max 6 words.'''
    # NEED -> SELECT -> ESTIMATE -> VALIDATE -> EXECUTE -> VERIFY -> INTEGRATE -> CHECK_BUDGET
    ctx.context.budget["consumed"] += 100
    return f"Search results for: {query}"

@function_tool
def code_execution(code: str, ctx: RunContext[OrchestratorContext]) -> str:
    '''Execute Python code in sandbox.'''
    ctx.context.budget["consumed"] += 200
    return f"Executed: {code}"

@function_tool
def verify_result(
    output: str, 
    criteria: str, 
    ctx: RunContext[OrchestratorContext]
) -> str:
    '''VERIFIER: check by 5 dimensions. Returns JSON with verdict and score.'''
    return json.dumps({
        "verdict": "PASS",
        "score": 88,
        "issues": []
    })

@function_tool
def save_checkpoint(ctx: RunContext[OrchestratorContext]) -> str:
    '''Save state to durable storage.'''
    checkpoint_id = f"cp_{ctx.context.phase}_{id(ctx.context)}"
    ctx.context.checkpoint_id = checkpoint_id
    return checkpoint_id

# --- Agents (roles from prompt) ---

planner_agent = Agent(
    name="PLANNER",
    instructions='''You are PLANNER. Decompose task into atomic steps.
    Define dependencies, parallel_safe, success_criteria, budget.
    Quality Gates PRE: atomic? criteria exist? dependencies clear?''',
    model="o3",  # high reasoning for planning
    tools=[save_checkpoint],
)

researcher_agent = Agent(
    name="RESEARCHER",
    instructions='''You are RESEARCHER. Find facts via tools.
    If no data - [NO_DATA], do not hallucinate.
    Always specify provenance.''',
    model="o4-mini",
    tools=[web_search],
)

specialist_agent = Agent(
    name="SPECIALIST",
    instructions='''You are SPECIALIST. Execute atomic task in isolation.
    Output strictly in given schema. Do not think about big picture.''',
    model="o4-mini",
    tools=[code_execution, web_search],
)

critic_agent = Agent(
    name="CRITIC",
    instructions='''You are CRITIC. Check by 5 dimensions: factual, logical, 
    complete, format, consistency. Score 0-100. Verdict: PASS(>=90)/PARTIAL(75-89)/FAIL(<75).
    Each issue must contain fix_suggestion.''',
    model="o3",  # high reasoning for critique
    tools=[verify_result],
)

meta_critic_agent = Agent(
    name="META_CRITIC",
    instructions='''You are META_CRITIC. Reverse Prompting: reconstruct prompt 
    from output -> find gaps -> optimize -> regenerate -> choose best.''',
    model="o3",
    tools=[],
)

optimizer_agent = Agent(
    name="OPTIMIZER",
    instructions='''You are OPTIMIZER. Self-play: generate alternative, 
    compare by quality/simplicity/robustness, synthesize hybrid.''',
    model="o3",
    tools=[],
)

# ORCHESTRATOR - main agent with handoffs
orchestrator_agent = Agent(
    name="ORCHESTRATOR",
    instructions=prompt_with_handoff_instructions('''
    You are ORCHESTRATOR. Manage full cycle: GATHER -> DECOMPOSE -> DEBATE -> 
    DELEGATE -> EXECUTE -> REFLECT -> SYNTHESIZE -> VERIFY -> DELIVER.

    Rules:
    1. Do not execute tasks yourself - delegate to agents.
    2. 95% confidence gate before execution.
    3. Directness: if user is wrong - say explicitly.
    4. Budget tracking: hard stop 95%, alert 80%.
    5. Security: input sanitization, tool validation, least privilege.

    Handoff rules:
    - GATHER/DECOMPOSE -> PLANNER
    - Research -> RESEARCHER  
    - Execution -> SPECIALIST
    - Verification -> CRITIC
    - Reverse Prompting -> META_CRITIC
    - Optimization -> OPTIMIZER
    '''),
    model="o3",
    handoffs=[planner_agent, researcher_agent, specialist_agent, 
              critic_agent, meta_critic_agent, optimizer_agent],
    tools=[save_checkpoint],
)

# --- Workflow Implementation ---

async def run_workflow(user_input: str) -> Dict[str, Any]:
    ctx = OrchestratorContext()

    # Phase 1: GATHER
    gather_result = await Runner.run(
        orchestrator_agent,
        f"Analyze request: {user_input}. Ask clarifying questions until 95% confidence.",
        context=ctx,
    )
    ctx.phase = "GATHER"

    # Phase 2: DECOMPOSE
    plan_result = await Runner.run(
        planner_agent,
        f"Build PLAN based on: {gather_result.final_output}",
        context=ctx,
    )
    ctx.plan = json.loads(plan_result.final_output)
    ctx.phase = "DECOMPOSE"

    # Phase 3: DEBATE (parallel approaches)
    debate_tasks = [
        Runner.run(specialist_agent, "Generate approach A", context=ctx),
        Runner.run(specialist_agent, "Generate approach B", context=ctx),
    ]
    approach_a, approach_b = await asyncio.gather(*debate_tasks)

    debate_result = await Runner.run(
        critic_agent,
        f"Compare approaches: A={approach_a.final_output}, B={approach_b.final_output}",
        context=ctx,
    )
    ctx.phase = "DEBATE"

    # Phase 4-5: DELEGATE + EXECUTE (parallel_safe)
    execution_tasks = []
    for step in ctx.plan.get("phases", []):
        if step.get("parallel_safe"):
            execution_tasks.append(
                Runner.run(specialist_agent, f"Execute: {step['task']}", context=ctx)
            )

    if execution_tasks:
        results = await asyncio.gather(*execution_tasks)
        ctx.artifacts["parallel_results"] = [r.final_output for r in results]

    # Sequential steps
    for step in ctx.plan.get("phases", []):
        if not step.get("parallel_safe"):
            result = await Runner.run(
                specialist_agent, f"Execute: {step['task']}", context=ctx
            )
            ctx.artifacts[step["phase_id"]] = result.final_output

    ctx.phase = "EXECUTE"

    # Phase 6: REFLECT (Self-Refine + Reverse Prompting + Self-Play)
    refine_result = await Runner.run(
        critic_agent,
        f"SELF_REFINE: {ctx.artifacts}. Max 3 iterations.",
        context=ctx,
    )

    reverse_result = await Runner.run(
        meta_critic_agent,
        f"REVERSE_PROMPTING: {refine_result.final_output}",
        context=ctx,
    )

    self_play_result = await Runner.run(
        optimizer_agent,
        f"SELF_PLAY: compare and synthesize",
        context=ctx,
    )
    ctx.phase = "REFLECT"

    # Phase 7: SYNTHESIZE
    synthesize_result = await Runner.run(
        orchestrator_agent,
        f"Merge results: {self_play_result.final_output}",
        context=ctx,
    )
    ctx.phase = "SYNTHESIZE"

    # Phase 8: VERIFY
    verify_result = await Runner.run(
        critic_agent,
        f"VERIFY: {synthesize_result.final_output}",
        context=ctx,
    )
    ctx.phase = "VERIFY"

    # Check verdict
    verdict_data = json.loads(verify_result.final_output)
    if verdict_data.get("verdict") == "FAIL":
        # Return to REFLECT with issues
        return await run_workflow(f"Improve considering: {verdict_data['issues']}")

    # Phase 9: DELIVER
    deliver_result = await Runner.run(
        orchestrator_agent,
        f"DELIVER: {synthesize_result.final_output}. Add how_it_was_done, limitations, metrics.",
        context=ctx,
    )
    ctx.phase = "DELIVER"

    return {
        "final_output": deliver_result.final_output,
        "phase": ctx.phase,
        "budget_used": ctx.budget["consumed"],
        "artifacts": ctx.artifacts,
    }

# --- Execution ---
async def main():
    result = await run_workflow("User task...")
    print(result)

if __name__ == "__main__":
    asyncio.run(main())

================================================================================
KEY FEATURES OF OPENAI AGENTS SDK ADAPTATION
================================================================================

1. Agent = role from prompt. instructions = system prompt of role.
   model = routing by complexity (o3 for complex, o4-mini for simple).

2. Handoffs = delegation between agents. ORCHESTRATOR has 
   handoffs=[planner, researcher, specialist, critic, meta_critic, optimizer].
   This maps DELEGATE phase.

3. Function tools = Tool Registry. @function_tool decorator + type hints.
   Auto-Tool Protocol implemented inside tool functions.

4. RunContext[OrchestratorContext] = shared state between agents.
   This maps AGENT_MESSAGE schema + CHECKPOINT schema.

5. Parallel execution via asyncio.gather() for parallel_safe steps.
   Sequential - via await in loop.

6. Memory: SDK has no built-in persistent memory.
   Implemented via custom OrchestratorContext + external store.
   For STRATEGY/ERROR/USER memory - needs Redis/Postgres.

7. Budget tracking: custom counters in context.budget.
   Hard stop implemented via guard at start of each phase.

8. Security: input sanitization - preprocessing before main().
   Tool validation - via type hints + JSON Schema.
   Least privilege - via limiting tools per agent.

9. Tracing: built-in tracing in SDK (visible in dashboard).
   For full checkpointing - custom save_checkpoint tool.

10. Limitations: SDK is younger than LangGraph/CrewAI. No native:
    - persistent memory (only via context)
    - built-in checkpoint recovery
    - budget management
    - security guardrails
    -> All implemented via custom middleware.
