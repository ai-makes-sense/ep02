"""The agent loop, in ~40 lines — ZERO setup, no API key. Run it first.

An agent = a brain + tools + a loop:  THINK -> ACT (use a tool) -> OBSERVE -> repeat.
Here the "brain" is a tiny stand-in (a few rules) so the loop runs with nothing installed.
Then see agent.py for the SAME loop with a real Claude brain + real tools.

    python3 mini_agent.py
"""


# --- TOOLS: the things the agent can actually DO -----------------------------

def search_flights(day):
    """Pretend to search flights. Returns a list of (airline, price)."""
    return [("SkyHop", 412), ("BlueJet", 289), ("Cloud9", 357)]


def add_to_calendar(title, when):
    """Pretend to add a calendar event. Returns a confirmation string."""
    return f"added '{title}' on {when}"


TOOLS = {"search_flights": search_flights, "add_to_calendar": add_to_calendar}


# --- BRAIN: decides the next step (a stand-in for an LLM) ---------------------

def decide(goal, memory):
    """Look at the goal + what we've seen so far, and pick the next action.
    Returns (thought, tool_name, args) — or (thought, None, None) when done."""
    if "flights" not in memory:
        return ("I need Friday's flight prices.", "search_flights", ["Friday"])
    if "booked" not in memory:
        cheapest = min(memory["flights"], key=lambda f: f[1])
        return (f"Cheapest is {cheapest[0]} (${cheapest[1]}). Add it to the calendar.",
                "add_to_calendar", [f"Flight {cheapest[0]}", "Friday 6pm"])
    return ("The flight is on the calendar. Goal complete.", None, None)


# --- THE LOOP: think -> act -> observe -> repeat -----------------------------

def run(goal, max_steps=6):
    print(f"GOAL: {goal}\n")
    memory = {}
    for step in range(1, max_steps + 1):
        thought, tool, args = decide(goal, memory)      # THINK
        print(f"[{step}] THINK:   {thought}")
        if tool is None:
            print("\nDONE.")
            return
        result = TOOLS[tool](*args)                      # ACT
        print(f"    ACT:     {tool}({', '.join(map(str, args))})")
        print(f"    OBSERVE: {result}\n")                # OBSERVE
        if tool == "search_flights":                    # remember, so the next THINK can use it
            memory["flights"] = result
        elif tool == "add_to_calendar":
            memory["booked"] = result
    print("\nStopped: hit the step limit (a simple guardrail!).")


if __name__ == "__main__":
    run("Find the cheapest flight on Friday and add it to my calendar.")
