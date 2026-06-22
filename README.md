# Ep2 — A tiny AI agent → a real one

Companion code for **"What are AI agents? — Explained simply"** on **AI Makes Sense**.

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
The same loop, but the brain is **Claude** and the tools are real: built-in **web search** to find a flight, and a **Google Calendar MCP** to put it on your calendar. You give the goal; it decides the steps.

**Setup:**
1. `uv add claude-agent-sdk` (Python 3.10+)
2. `export ANTHROPIC_API_KEY=sk-ant-...` (from platform.claude.com)
3. **Google Calendar MCP** (community server, needs Node): runs via `npx @cocal/google-calendar-mcp`. One-time Google OAuth — create an OAuth *Desktop* client, enable the Calendar API, save the credentials to `./gcp-oauth.keys.json`; first run opens a browser to authorize. Steps: https://github.com/nspady/google-calendar-mcp
4. Run it:
   ```bash
   uv run python agent.py
   ```
   Watch it **THINK** (Claude reasoning) and **ACT** (real tool calls — `WebSearch`, then the calendar MCP).

> `permission_mode="bypassPermissions"` auto-approves tool use — fine for a local demo you trust. Web-search flight prices are illustrative, not a booking engine.

## Make it yours
- Change `GOAL`. Swap in other MCP servers (Gmail, Slack, your database) — that's the Episode 1 idea: **MCP = the agent's tools**.
- **Episode 3** goes deeper on building agents with the Claude Agent SDK.

MIT licensed · built by **AI Makes Sense**.
