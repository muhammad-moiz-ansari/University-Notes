# Lab 01 — Build an Anthropic-Powered Observable ReAct Agent

This Week 1 lab builds a Student Support / Course Policy Agent manually. Claude dynamically selects tools from the current goal, actions and observations. There is no production rule-based decision model.

```text
Student goal
    ↓
Claude decision
    ├── tool action → policy validation → Python tool → observation → updated state ─┐
    └── final answer                                                               │
          ↑                                                                        │
          └──────────────────────── next bounded Claude call ──────────────────────┘
```

The model proposes. The harness validates and authorizes. Python tools execute. Evaluation checks both the answer and trajectory.

## Important terminology

- `AnthropicBaseline`: one Claude call, no tools and no observation loop.
- `AnthropicModel`: Claude returns one structured next-action decision at a time.
- `ReActAgent`: provider-independent harness that executes the bounded decision/action/observation loop.
- `failure_scenarios.py`: scripted fault injection only; it is not used as the classroom agent model.

## Files

- `lab01.ipynb`: recommended classroom walkthrough.
- `agent/model.py`: Anthropic baseline and agent decision adapters plus LLMOps instrumentation.
- `agent/tools.py`: deterministic Python tools and tool contracts.
- `agent/agent.py`: state, manual loop, dispatcher, retries, approval and termination.
- `agent/logger.py`: append-only JSONL evidence.
- `evals/cases.json`: ten shared baseline/agent cases.
- `evaluate.py`: paid Anthropic comparison plus free scripted failure experiments.
- `failure_scenarios.py`: test doubles for wrong-tool, retry, loop and approval demonstrations.
- `tests/test_lab01.py`: tests the harness without spending API credits.
- `optional_framework/`: optional LangGraph version powered by Claude.

## 1. Setup

Use Python 3.11+ and open this lab folder in VS Code.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Open `.env` and replace only the placeholder:

```text
ANTHROPIC_API_KEY=your-real-key
ANTHROPIC_MODEL=claude-haiku-4-5-20251001
```

`claude-haiku-4-5-20251001` is the lowest-cost non-retired Claude model on Anthropic's first-party API as checked on 2026-08-23. Its documented price is $1 per million input tokens and $5 per million output tokens. Recheck pricing before a future semester. Never show `.env` during class, send it to students, print it, or commit it. Each student should use their own authorized key or a controlled institutional setup.

## 2. Run one agent task

```python
from agent import AnthropicModel, ReActAgent

model = AnthropicModel()
agent = ReActAgent(model, max_steps=5)

run = agent.run(
    "The deadline was Friday. If I submit Sunday, what penalty applies?"
)

print(run["final_answer"])
print(run["trajectory"])
```

This makes multiple Anthropic API calls when multiple decisions are necessary.

## 3. Run the notebook

Open `lab01.ipynb`, select the `.venv` kernel, and execute cells in order. The notebook checks that the key exists without displaying it.

## 4. Evaluation and API usage

The full experiment calls both Claude systems on ten cases:

```powershell
python evaluate.py
```

This makes paid API requests. Run it only after the one-case demonstration works. Results may vary because Claude is a probabilistic decision-maker even with temperature set to zero.

The comparison measures:

- verified task success;
- expected tools and order;
- maximum acceptable steps;
- latency and token usage;
- estimated cost when rates are configured;
- failures, retries and termination reasons.

## 5. Tests and free failure experiments

Unit tests use an explicitly named test double and do not call Anthropic:

```powershell
python -m pytest -q
```

The six failure scenarios are also free:

```powershell
python -c "from evaluate import run_failure_experiments; print(run_failure_experiments())"
```

They demonstrate:

1. unknown tool rejection;
2. a failed tool followed by one retry;
3. repeated actions stopped at `max_steps`;
4. approval required;
5. approval rejected;
6. approval granted and side effect executed.

## 6. LLMOps and AgentOps

Each Claude call records model, prompt/schema version, latency, input/output tokens, cost estimate, input state, structured output and errors in `logs/model_runs.jsonl`.

Each complete task records trajectory, observations, model calls, tool calls, retries, failures, total tokens, total latency, cost estimate and termination in `logs/agent_runs.jsonl`.

The provided `.env.example` contains the verified Haiku 4.5 rates for cost estimation. Because prices can change, verify them before future course offerings.

## 7. Boundaries

The harness enforces:

- registered and allowed tools only;
- maximum steps;
- tool-failure and retry budgets;
- approval for side-effecting tools;
- operational logging;
- explicit termination states.

Claude selects actions, but Claude does not directly call Python functions or authorize side effects.

## 8. Optional framework comparison

After understanding the manual loop, follow `optional_framework/README.md`. It shows the same Claude-driven cycle expressed as a LangGraph graph.
