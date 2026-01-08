from typing import TypedDict, List, Dict, Optional, Annotated


# Domain specific states
class ResearchPlan(TypedDict):
    topics: List[str]
    subtopics: Dict[str, List[str]]
    priorities: Dict[str, int]
    rationale: Dict[str, str]


class PlannerGrounding(TypedDict):
    canonical_query: str
    discovered_terms: List[str]
    topic_clusters: List[str]


class ResearchTarget(TypedDict):
    topic: str
    subtopic: str
    query: str


class ResearchArtifact(TypedDict):
    topic: str
    subtopic: str
    query_used: str
    sources: List[str]
    raw_snippets: List[str]
    notes: Optional[str]


class EvaluationResult(TypedDict):
    score: float
    weaknesses: List[str]
    recommendations: List[str]


# Reducers
def append_list(old: list | None, new: list | None) -> list:
    if old is None:
        old = []
    if new is None:
        new = []
    return old + new


def increment(old: int | None, new: int | None) -> int:
    return (old or 0) + (new or 0)


def overwrite(_, new):
    return new


# Main Graph State
class GraphState(TypedDict, total=False):
    # User & Intent
    raw_query: str
    canonical_query: Annotated[Optional[str], overwrite]

    # Planner-Time Web Grounding
    planner_grounding: Annotated[Optional[PlannerGrounding], overwrite]

    # Planning
    plan: Annotated[Optional[ResearchPlan], overwrite]
    plan_approved: Annotated[Optional[bool], overwrite]
    user_feedback: Annotated[Optional[str], overwrite]

    # Research Execution
    research_artifacts: Annotated[List[ResearchArtifact], append_list]
    research_targets: Annotated[Optional[List[ResearchTarget]], overwrite]

    # Control Flags
    coverage_gaps_found: Annotated[Optional[bool], overwrite]
    re_research_required: Annotated[Optional[bool], overwrite]

    # Evaluation
    evaluation: Annotated[Optional[EvaluationResult], overwrite]

    # Loop Safety
    planning_iterations: Annotated[int, increment]
    research_iterations: Annotated[int, increment]

    # Final Output
    final_report: Annotated[Optional[str], overwrite]
