"""A REAL AI agent with the Claude Agent SDK — runs with almost no setup.

Same loop as mini_agent.py (THINK -> ACT -> OBSERVE -> repeat), but the brain is Claude
and the tools are real:
  - built-in WEB SEARCH to look something up
  - a tiny NOTES tool — a little MCP server defined right here in the file — to save what it finds

You give it the goal; it decides the steps. The only setup is an Anthropic API key:
no OAuth, no Node, no external servers. (Want zero setup at all? Run mini_agent.py.)

    export ANTHROPIC_API_KEY=sk-ant-...
    uv run python agent.py
"""
import asyncio
from pathlib import Path

from claude_agent_sdk import (
    query,
    tool,
    create_sdk_mcp_server,
    ClaudeAgentOptions,
    AssistantMessage,
    ResultMessage,
    TextBlock,
    ToolUseBlock,
)

NOTES = Path("notes.md")


# --- A TOOL the agent can use, defined right here (an in-process MCP server) ---
@tool("save_to_notes", "Append one line to the user's local notes.md file.", {"text": str})
async def save_to_notes(args):
    line = args["text"].strip()
    with NOTES.open("a") as f:
        f.write(f"- {line}\n")
    return {"content": [{"type": "text", "text": f"Saved to {NOTES}: {line}"}]}


notes_server = create_sdk_mcp_server(name="notes", version="1.0.0", tools=[save_to_notes])

GOAL = (
    "Find one solid, beginner-friendly resource for learning about AI agents. "
    "Then save its title, its link, and a one-sentence summary to my notes."
)

options = ClaudeAgentOptions(
    model="claude-opus-4-8",
    system_prompt=(
        "You are a concise personal research assistant. Work step by step: search the web, "
        "pick one good resource, then save it with the notes tool. One short sentence per step."
    ),
    mcp_servers={"notes": notes_server},
    # SCOPED allowlist — the agent can ONLY web-search and save notes; nothing else runs.
    # This is the safe pattern. Never use permission_mode="bypassPermissions" in real code —
    # it auto-approves EVERY tool (including shell), which you almost never want.
    allowed_tools=["WebSearch", "mcp__notes__save_to_notes"],
    max_turns=10,
)


async def main():
    print(f"GOAL: {GOAL}\n")
    async for message in query(prompt=GOAL, options=options):
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if isinstance(block, TextBlock) and block.text.strip():
                    print(f"THINK:   {block.text.strip()}")
                elif isinstance(block, ToolUseBlock):           # the agent reaching for a tool
                    print(f"ACT:     {block.name}  {block.input}")
        elif isinstance(message, ResultMessage):
            print(f"\nDONE — check {NOTES}.")


if __name__ == "__main__":
    asyncio.run(main())
