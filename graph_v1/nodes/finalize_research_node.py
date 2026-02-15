from typing import cast

from graph_v1.states import GraphState


# Node-7
def finalize_research_execution(state: "GraphState") -> "GraphState":
    """
    Finalize research execution and detect coverage gaps.
    
    Coverage gaps refer to missing ResearchArtifacts that 
    are necessary to understand the topic[s]
    """

    plan = state.get("plan")
    artifacts = state.get("research_artifacts", [])

    covered_topics = {a["topic"] for a in artifacts}
    required_topics = set(plan.get("topics", [])) if plan else set()

    state["coverage_gaps_found"] = not required_topics.issubset(covered_topics)
    state["research_iterations"] = state.get("research_iterations", 0) + 1

    return cast("GraphState", state)
