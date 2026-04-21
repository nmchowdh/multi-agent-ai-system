from llm import call_llm

SYSTEM_PROMPT = """
You are a professional writer.

Using the research provided, generate a clear, well-structured final answer.

Make it:
- easy to read
- logically organized
- polished
"""


def write(goal, research_results):
    combined = "\n\n".join(research_results)

    prompt = f"""
Goal: {goal}

Research Findings:
{combined}

Write the final output.
"""

    return call_llm(SYSTEM_PROMPT, prompt)