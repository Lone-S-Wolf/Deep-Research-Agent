from typing import cast

from langgraph.types import interrupt, Command

from graph_v1.states import GraphState

from graph_v1.schemas.human_plan_review_schema import HumanPlanReviewCommand


# Node-4
def human_review_plan(state: "GraphState"):
    """
    Human-in-the-loop plan review node.

    This node always interrupts execution and waits for a Command
    to resume the graph.
    """

    # Interrupt execution and expose the plan to the user
    resume_payload: HumanPlanReviewCommand = interrupt(
        {
            "plan": state.get("plan"),
            "planning_iterations": state.get("planning_iterations"),
        }
    )

    # Validate decision
    decision = resume_payload.get("decision")
    feedback = resume_payload.get("feedback")

    if decision == "approve":
        return Command(
            update={
                "plan_approved": True,
                "user_feedback": None,
            }
        )

    # Default: revise / feedback path
    return Command(
        update={
            "plan_approved": False,
            "user_feedback": feedback,
        }
    )
