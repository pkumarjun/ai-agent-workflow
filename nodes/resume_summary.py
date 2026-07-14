from graph.state import ChainState
from config.llm import llm
from prompts.resume_prompt import resume_summary_prompt


def generate_resume_summary(state: ChainState):
    print("Step 1/2: Generating resume summary...")
    prompt = resume_summary_prompt(state["job_description"])
    response = llm.invoke(prompt)
    print("✓ Resume summary completed")
    return {
        **state,
        "resume_summary": response.content
    }