from planner import create_plan
from researcher import research
from writer import write


def run_agent(goal):
    print("\n🧠 Planning...")
    plan = create_plan(goal)

    steps = plan["steps"]

    research_results = []

    for step in steps:
        print(f"\n🔍 Researching Step {step['id']}: {step['task']}")
        result = research(step["task"])
        research_results.append(result)

    print("\n✍️ Writing final output...")
    final = write(goal, research_results)

    return final


if __name__ == "__main__":
    goal = input("Enter your goal: ")
    output = run_agent(goal)

    print("\n✅ FINAL OUTPUT:\n")
    print(output)