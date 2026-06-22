# A tiny AI agent → a real one

Companion code for the **AI Makes Sense** episode *"What are AI agents? — Explained simply."*

An AI agent = **a brain + tools + a loop**:
> **THINK** → **ACT** (use a tool) → **OBSERVE** (read the result) → repeat, until done.

Two files, the **same loop** — start tiny, then go real.

## 1. `mini_agent.py` — the loop, zero setup
The "brain" is a few rules (no LLM), so it runs with **nothing installed**:
```bash
python3 mini_agent.py
```
You'll watch it reason — THINK → ACT → OBSERVE — one step at a time.

## 2. `agent.py` — the real thing (Claude Agent SDK)
The same loop, but the brain is **Claude** and the tools are real: built-in **web search** + a tiny **notes tool** (a little MCP server defined right in the file). It looks something up and saves it to `notes.md`. A realistic little personal research assistant.

**Setup is just one key — no OAuth, no Node, no external servers:**
```bash
uv add claude-agent-sdk            # Python 3.10+
export ANTHROPIC_API_KEY=sk-ant-...   # from platform.claude.com
uv run python agent.py
```
Watch it **THINK** (Claude reasoning) and **ACT** (real tool calls — `WebSearch`, then `save_to_notes`), then open the `notes.md` it wrote.

### Safety (worth copying)
The agent gets a **scoped allowlist** — `allowed_tools=["WebSearch", "mcp__notes__save_to_notes"]` — so it can *only* search and save notes; nothing else runs. **Don't use `permission_mode="bypassPermissions"` in real code** — it auto-approves *every* tool (including the shell), which you almost never want.

## Make it yours
- **Add a tool:** write a function, decorate it with `@tool`, add it to the server + the allowlist.
- **Swap in an external MCP server** (filesystem, GitHub, your database, your calendar…) via `mcp_servers` the exact same way — that's the Episode 1 idea: **MCP = the agent's tools**.
- **Change the `GOAL`.**

**Episode 3** goes deeper on building agents with the Claude Agent SDK.

MIT licensed · built by **AI Makes Sense**.
