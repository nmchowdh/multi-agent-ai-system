from llm import call_llm

SYSTEM_PROMPT = """
You are a research agent.

For the given task, provide:
- key facts
- important insights
- concise explanation

Be factual and structured.
"""

def research(task):
    return call_llm(SYSTEM_PROMPT, f"Research this task:\n{task}")