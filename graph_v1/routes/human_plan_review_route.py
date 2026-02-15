from graph_v1.states import GraphState


# Route after Node-4
def route_after_plan_review(state: GraphState) -> str:
    """
    Decide next step after human review.
    """

    if state.get("plan_approved") is True:
        return "research_execution"

    return "create_research_plan"
