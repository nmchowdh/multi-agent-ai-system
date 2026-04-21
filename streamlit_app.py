import streamlit as st
from planner import create_plan
from researcher import research
from writer import write

# Page settings
st.set_page_config(
    page_title="Multi-Agent AI Research & Writing System",
    page_icon="🤖",
    layout="wide"
)

# Main title
st.title("🤖 Multi-Agent AI Research & Writing System")
st.markdown("Use Planner → Researcher → Writer agents to generate polished AI output.")


# Function to run the full agent workflow
def run_agent(goal):
    # Step 1: Planner Agent
    plan = create_plan(goal)
    steps = plan.get("steps", [])

    # Step 2: Researcher Agent
    research_results = []

    for step in steps:
        result = research(step["task"])
        research_results.append({
            "step": step,
            "result": result
        })

    # Step 3: Writer Agent
    final_output = write(
        goal,
        [item["result"] for item in research_results]
    )

    return plan, research_results, final_output


# User input box
user_goal = st.text_area(
    "Enter your goal:",
    placeholder="Example: Write a beginner guide on investing in stocks",
    height=150
)

# Run button
if st.button("Run AI Agents"):
    if not user_goal.strip():
        st.warning("Please enter a goal first.")
    else:
        with st.spinner("Running Planner, Researcher, and Writer agents..."):
            try:
                plan, research_results, final_output = run_agent(user_goal)

                st.success("Agents completed successfully!")

                # Planner output
                st.subheader("🧠 Planner Agent Output")
                for step in plan.get("steps", []):
                    st.write(f"Step {step['id']}: {step['task']}")

                # Researcher output
                st.subheader("🔍 Researcher Agent Output")
                for item in research_results:
                    st.markdown(f"### Step {item['step']['id']}: {item['step']['task']}")
                    st.write(item["result"])

                # Final writer output
                st.subheader("✍️ Writer Agent Final Output")
                st.write(final_output)

            except Exception as e:
                st.error(f"Error: {str(e)}")
