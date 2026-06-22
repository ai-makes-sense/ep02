"""A REAL AI agent with the Claude Agent SDK.

Same loop as mini_agent.py (THINK -> ACT -> OBSERVE -> repeat), but now the brain is
Claude and the tools are real: it uses built-in **web search** to find a flight, then a
**Google Calendar MCP** server to put it on your calendar. You just give it the goal —
it decides the steps.

Setup (see README.md): an Anthropic API key + a Google Calendar MCP server (OAuth).
Want it to run with zero setup? Start with mini_agent.py instead.

    uv run python agent.py
"""
import asyncio

from claude_agent_sdk import (
    query,
    ClaudeAgentOptions,
    AssistantMessage,
    ResultMessage,
    TextBlock,
    ToolUseBlock,
)

GOAL = (
    "Find an affordable flight next Friday from San Francisco (SFO) to New York (JFK). "
    "Use web search to find current options, pick a cheap one, then add it to my Google "
    "Calendar as an event titled 'Flight SFO -> JFK' at the departure time. "
    "Then tell me what you scheduled."
)

options = ClaudeAgentOptions(
    model="claude-opus-4-8",
    system_prompt=(
        "You are a concise travel assistant. Work step by step: search the web for flights, "
        "pick a good cheap option, then create the calendar event. One short sentence per step."
    ),
    # The agent's TOOLS: built-in web search + a Google Calendar MCP server (configured below).
    allowed_tools=["WebSearch"],
    mcp_servers={
        # Community Google Calendar MCP server (Node). See README for the one-time OAuth setup.
        "gcal": {
            "command": "npx",
            "args": ["-y", "@cocal/google-calendar-mcp"],
            "env": {"GOOGLE_OAUTH_CREDENTIALS": "./gcp-oauth.keys.json"},
        }
    },
    permission_mode="bypassPermissions",  # auto-approve tool use — fine for a local demo you trust
    max_turns=12,
)


async def main():
    print(f"GOAL: {GOAL}\n")
    async for message in query(prompt=GOAL, options=options):
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if isinstance(block, TextBlock) and block.text.strip():
                    print(f"THINK:   {block.text.strip()}")
                elif isinstance(block, ToolUseBlock):          # the agent reaching for a tool
                    print(f"ACT:     {block.name}  {block.input}")
        elif isinstance(message, ResultMessage):
            print("\nDONE.")


if __name__ == "__main__":
    asyncio.run(main())
