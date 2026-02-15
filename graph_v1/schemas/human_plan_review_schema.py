from typing import TypedDict, Literal, Optional


# Schema to get structured input via interrupt at Node-4
class HumanPlanReviewCommand(TypedDict):
    """
    Command payload expected when resuming after human review.
    """

    decision: Literal["approve", "revise"]
    feedback: Optional[str]
