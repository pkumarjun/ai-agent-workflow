from graph.state import ChainState
from config.llm import llm
from prompts.cover_prompt import cover_letter_prompt


def generate_cover_letter(state: ChainState):
    print("Step 2/2: Generating cover letter...")
    prompt = cover_letter_prompt(state["resume_summary"])
    response = llm.invoke(prompt)
    print("✓ Cover letter completed")
    return {
        **state,
        "cover_letter": response.content
    }