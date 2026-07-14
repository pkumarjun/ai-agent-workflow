from langgraph.graph import StateGraph, START, END

from graph.state import ChainState
from nodes.resume_summary import generate_resume_summary
from nodes.cover_letter import generate_cover_letter


def build_graph():

    workflow = StateGraph(ChainState)

    workflow.add_node(
        "generate_resume_summary",
        generate_resume_summary
    )

    workflow.add_node(
        "generate_cover_letter",
        generate_cover_letter
    )

    workflow.add_edge(
        START,
        "generate_resume_summary"
    )

    workflow.add_edge(
        "generate_resume_summary",
        "generate_cover_letter"
    )

    workflow.add_edge(
        "generate_cover_letter",
        END
    )

    return workflow.compile()