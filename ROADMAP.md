# FinanceBuddy Roadmap

One project that grows with each LangChain Academy course. Each phase ends with something usable.

## Phase 1 — Intro to LangChain, Module 1
Models, prompting, tools, web search, memory.
- [ ] Create sample transactions CSV and load it
- [ ] Tools: data overview, spending by category, search transactions, web search
- [ ] Agent with system prompt + conversation memory (`InMemorySaver`)
- [ ] Terminal chat: `uv run python -m financebuddy`
- [ ] Multimodal (1.4): answer questions from a photo of a receipt

**Usable state:** "How much did I spend on food in October?" works.

## Phase 2 — Intro to LangChain, Modules 2–3
MCP, runtime context, state, multi-agent, RAG/SQL bonus, managing messages, HITL, dynamic prompts/models/tools.
- [ ] Import raw bank statements (no category column) → LLM categorizer with **structured output**
- [ ] Move transactions into SQLite and give the agent a SQL tool (bonus_sql)
- [ ] RAG over finance docs: credit card T&Cs, tax rules, your budgeting notes (bonus_rag)
- [ ] Runtime context: user profile (currency, monthly budget, goals)
- [ ] Custom state: running budget alerts
- [ ] HITL: confirm before changing a category or deleting data
- [ ] Dynamic model: cheap model for simple lookups, strong model for analysis
- [ ] Message trimming/summarizing for long chats
- [ ] Expose the finance tools as an MCP server

**Usable state:** Drop in a real statement, it gets categorized and you can chat with it.

## Phase 3 — Introduction to Deep Agents
- [ ] Planner with todos for "do my monthly review"
- [ ] Subagents: categorizer, analyst, advisor
- [ ] Virtual filesystem: write `reports/2026-11.md` monthly reports

**Usable state:** One command produces a full monthly review report.

## Phase 4 — Building Reliable Agents with LangSmith
- [ ] Tracing on every run
- [ ] Labeled dataset: transactions → correct category
- [ ] Evaluators: category accuracy, "numbers match the tools" (no hallucinated totals), report quality
- [ ] Compare models/prompts with experiments

**Usable state:** You can show numbers proving it is accurate.

## Phase 5 — Building and Deploying Managed Agents
- [ ] Package config and secrets, deploy
- [ ] Scheduled monthly review run

**Usable state:** It runs in the cloud on its own.

## Phase 6 — Introduction to LangSmith Agent Server
- [ ] API with threads, streaming, background runs
- [ ] Statement upload endpoint
- [ ] Hook up a chat UI (agent-chat-ui)

**Usable state:** Upload a statement and chat with your money from anywhere.

## Phase 7 — Monitoring Production Agents
- [ ] Dashboards: cost, latency, errors
- [ ] Alerts
- [ ] User feedback → category corrections flow back into the eval dataset

**Usable state:** A production-style agent that gets better from your corrections.

## Privacy note
Use sample or anonymized data until you trust the setup. Real bank data is sent to whatever model provider you use.
