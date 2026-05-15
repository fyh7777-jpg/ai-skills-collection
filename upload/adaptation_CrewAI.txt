================================================================================
ADAPTATION: CrewAI (Role-Based + Task-Based)
================================================================================

[АРХИТЕКТУРНЫЕ МАППИНГИ]
--------------------------------------------------------------------------------
ORCHESTRATOR v2026.04.29.FINAL  →  CrewAI компонент

ORCHESTRATOR (координация)
  → Crew (класс, управляющий процессом)

PLANNER / SPECIALIST / RESEARCHER / EXECUTOR
  → Agent (роль + goal + backstory + tools)

Task (атомарная задача)
  → Task (description, expected_output, agent, context)

DEBATE фаза
  → Custom Process: sequential с loop-back или 
    parallel task group с агрегацией

VERIFIER / CRITIC / META_CRITIC
  → Agent с role="Quality Auditor" + Task с review logic

Memory (4 типа)
  → Crew Memory (short-term + long-term через RAG) + 
    Custom MemoryProvider для STRATEGY/ERROR/USER

Tool Registry
  → Agent.tools: list[BaseTool]

AGENT_MESSAGE schema
  → Task.context (передача между задачами)

CHECKPOINT
  → Crew.kickoff() возвращает результат; 
    для persistence — обёртка с сохранением state

Budget / Security / Error Recovery
  → Custom callbacks / middleware (CrewAI не нативно поддерживает)

[КОДОВЫЙ СКЕЛЕТ CREWAI]
--------------------------------------------------------------------------------

from crewai import Agent, Task, Crew, Process
from crewai.tools import BaseTool
from langchain_openai import ChatOpenAI
from typing import List, Dict, Any

# --- LLM с routing по complexity ---
llm_opus = ChatOpenAI(model="claude-opus-4.7", temperature=0.1)
llm_sonnet = ChatOpenAI(model="claude-sonnet-4.6", temperature=0.2)
llm_haiku = ChatOpenAI(model="claude-haiku-4.0", temperature=0.3)

# --- Tools ---
class WebSearchTool(BaseTool):
    name: str = "web_search"
    description: str = "Поиск актуальной информации"
    def _run(self, query: str) -> str:
        # Auto-Tool Protocol: NEED→SELECT→ESTIMATE→VALIDATE→EXECUTE→VERIFY→INTEGRATE→CHECK_BUDGET
        return f"Search results for: {query}"

class CodeExecutionTool(BaseTool):
    name: str = "code_execution"
    description: str = "Выполнение Python-кода"
    def _run(self, code: str) -> str:
        return f"Executed: {code}"

tools = [WebSearchTool(), CodeExecutionTool()]

# --- Agents (роли из промпта) ---
planner = Agent(
    role="PLANNER",
    goal="Декомпозировать задачу на атомарные шаги с бюджетом и зависимостями",
    backstory="Ты эксперт по планированию. Разбиваешь сложное на простое.",
    llm=llm_opus,
    tools=[],
    verbose=True,
    allow_delegation=False,
)

researcher = Agent(
    role="RESEARCHER",
    goal="Добывать недостающую информацию через инструменты",
    backstory="Ты исследователь. Не галлюцинируешь — находишь факты.",
    llm=llm_sonnet,
    tools=tools,
    verbose=True,
    allow_delegation=False,
)

specialist = Agent(
    role="SPECIALIST",
    goal="Выполнять атомарные задачи в изоляции",
    backstory="Ты узкий эксперт. Не думаешь о большой картине.",
    llm=llm_sonnet,
    tools=tools,
    verbose=True,
    allow_delegation=False,
)

critic = Agent(
    role="CRITIC",
    goal="Проверять результаты по 5 dimensions: factual, logical, complete, format, consistency",
    backstory="Ты беспощадный аудитор качества. Находишь ошибки там, где другие их не видят.",
    llm=llm_opus,
    tools=[],
    verbose=True,
    allow_delegation=False,
)

meta_critic = Agent(
    role="META_CRITIC",
    goal="Применять Reverse Prompting для оптимизации",
    backstory="Ты инженер промптов второго порядка. Реконструируешь и улучшаешь.",
    llm=llm_opus,
    tools=[],
    verbose=True,
    allow_delegation=False,
)

optimizer = Agent(
    role="OPTIMIZER",
    goal="Генерировать альтернативные решения и синтезировать лучшее",
    backstory="Ты оптимизатор. Всегда ищешь более элегантное решение.",
    llm=llm_opus,
    tools=[],
    verbose=True,
    allow_delegation=False,
)

# --- Tasks (фазы workflow) ---

task_gather = Task(
    description="Проанализировать запрос пользователя. Задать уточняющие вопросы до 95% уверенности. Фиксация: goal, constraints, audience, output_format.",
    expected_output="Структурированный бриф с confidence_score",
    agent=planner,
)

task_decompose = Task(
    description="Разбить задачу на атомарные шаги. Определить dependencies, parallel_safe, success_criteria, model_config, budget.",
    expected_output="PLAN schema (JSON)",
    agent=planner,
    context=[task_gather],  # зависимость
)

task_research = Task(
    description="Добыть недостающую информацию. Использовать tools. Пометить [NO_DATA] при отсутствии.",
    expected_output="Research findings с provenance",
    agent=researcher,
    context=[task_decompose],
)

# DEBATE: параллельные задачи для 2+ подходов
task_debate_approach_1 = Task(
    description="Сгенерировать подход A к решению задачи",
    expected_output="Approach A description",
    agent=specialist,
    context=[task_decompose, task_research],
)

task_debate_approach_2 = Task(
    description="Сгенерировать подход B к решению задачи",
    expected_output="Approach B description",
    agent=specialist,
    context=[task_decompose, task_research],
)

task_debate_verdict = Task(
    description="Сравнить подходы A и B. Выбрать лучший по логике, рискам, эффективности.",
    expected_output="Selected approach + обоснование",
    agent=critic,
    context=[task_debate_approach_1, task_debate_approach_2],
)

# EXECUTE: параллельные задачи для parallel_safe шагов
task_execute_1 = Task(
    description="Выполнить шаг 1 плана",
    expected_output="Результат шага 1 в заданном schema",
    agent=specialist,
    context=[task_debate_verdict],
)

task_execute_2 = Task(
    description="Выполнить шаг 2 плана (parallel_safe)",
    expected_output="Результат шага 2 в заданном schema",
    agent=specialist,
    context=[task_debate_verdict],
)

# REFLECT
task_self_refine = Task(
    description="SELF_REFINE: Generate → Critique → Refine. Max 3 итерации.",
    expected_output="Улучшенный результат",
    agent=critic,
    context=[task_execute_1, task_execute_2],
)

task_reverse_prompt = Task(
    description="REVERSE_PROMPTING: реконструировать промпт, найти gaps, оптимизировать, перегенерировать.",
    expected_output="Optimized prompt + improved output",
    agent=meta_critic,
    context=[task_self_refine],
)

task_self_play = Task(
    description="SELF_PLAY: сгенерировать альтернативу, сравнить, синтезировать.",
    expected_output="Best or hybrid solution",
    agent=optimizer,
    context=[task_reverse_prompt],
)

# SYNTHESIZE
task_synthesize = Task(
    description="Объединить результаты. Проверить consistency. При конфликте — арбитраж.",
    expected_output="Unified draft",
    agent=planner,  # ORCHESTRATOR роль
    context=[task_self_play],
)

# VERIFY
task_verify = Task(
    description="VERIFIER: factual, logical, complete, format, consistency. Score 0-100. Verdict: PASS(≥90)/PARTIAL(75-89)/FAIL(<75).",
    expected_output="VERIFICATION_RESULT schema",
    agent=critic,
    context=[task_synthesize],
)

# DELIVER
task_deliver = Task(
    description="Финальный ответ: результат + how_it_was_done + limitations + metrics + next_step.",
    expected_output="Финальный ответ пользователю",
    agent=planner,
    context=[task_verify],
)

# --- Crew Assembly ---
# Process.HIERARCHICAL: manager (ORCHESTRATOR) управляет агентами
# Process.SEQUENTIAL: строго последовательно (для debug)

crew = Crew(
    agents=[planner, researcher, specialist, critic, meta_critic, optimizer],
    tasks=[
        task_gather, task_decompose, task_research,
        task_debate_approach_1, task_debate_approach_2, task_debate_verdict,
        task_execute_1, task_execute_2,
        task_self_refine, task_reverse_prompt, task_self_play,
        task_synthesize, task_verify, task_deliver,
    ],
    process=Process.hierarchical,  # ORCHESTRATOR управляет
    manager_llm=llm_opus,
    memory=True,  # short-term + long-term через RAG
    verbose=True,
)

# --- Execution ---
result = crew.kickoff(inputs={"user_request": "Задача пользователя..."})
print(result)

================================================================================
КЛЮЧЕВЫЕ ОСОБЕННОСТИ CREWAI АДАПТАЦИИ
================================================================================

1. Agent = роль из промпта. backstory заменяет system prompt.
   goal = explicit success criteria.

2. Task = фаза workflow. context = передача артефактов между фазами.
   Это маппинг AGENT_MESSAGE schema.

3. Process.hierarchical = ORCHESTRATOR управляет делегированием.
   manager_llm = Opus (согласно routing engine).

4. DEBATE реализуется через parallel tasks (approach_1, approach_2) 
   + verdict task с их контекстом.

5. Memory: CrewAI имеет встроенную short-term + long-term (RAG).
   Для STRATEGY/ERROR/USER memory — нужен кастомный MemoryProvider.

6. Tool Registry: Agent.tools = список BaseTool.
   Auto-Tool Protocol реализуется внутри tool._run().

7. Budget / Security / Error Recovery — не нативны в CrewAI.
   Требуют custom callbacks или middleware-обёртки.

8. Checkpointing: Crew.kickoff() возвращает результат.
   Для persistence между сессиями — сохранять inputs/outputs 
   и восстанавливать через /resume command.
