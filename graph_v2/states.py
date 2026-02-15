from typing import TypedDict, List, Dict, Optional

class PlannerGrounding(TypedDict):
    canonical_query: str
    discovered_terms: List[str]
    topic_clusters: List[str]


class ResearchPlan(TypedDict):
    topics: List[str]
    subtopics: Dict[str, List[str]]
    priorities: Dict[str, int]
    rationale: Dict[str, str]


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

class GraphState(TypedDict, total=False):
    raw_query: str

    # Query normalization & epistemic diversification
    canonical_query: str
    grounding_queries_by_level: Dict[str, str]
    epistemic_order: List[str]

    # Planner-time web grounding
    planner_grounding_by_level: Dict[str, PlannerGrounding]

    # Planning the research
    plans_by_level: Dict[str, ResearchPlan]

    plan_approved: Optional[str]
    plan_feedback_by_level: Dict[str, str]

    # Research preparation
    research_targets_by_level: Dict[str, List[ResearchTarget]]

    # Research execution
    research_artifacts_by_level: Dict[str, List[ResearchArtifact]]

    # Coverage
    coverage_gaps_by_level: Dict[str, bool]
    coverage_gaps_detail_by_level: Dict[str, List[str]]

    # Final output
    final_report: str

    # Research control
    research_iterations: int
    max_research_iterations: int