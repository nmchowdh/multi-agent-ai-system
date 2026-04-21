from llm import call_llm
import json

SYSTEM_PROMPT = """
You are a planning agent.

Break the user's goal into clear, ordered steps.

Return ONLY valid JSON:
{
  "steps": [
    {"id": 1, "task": "..."},
    {"id": 2, "task": "..."}
  ]
}
"""


def create_plan(goal):
    response = call_llm(SYSTEM_PROMPT, f"Goal: {goal}")

    try:
        plan = json.loads(response)
    except:
        raise ValueError("Planner returned invalid JSON:\n" + response)

    return plan