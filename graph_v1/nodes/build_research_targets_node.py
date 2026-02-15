from typing import cast, List

from graph_v1.states import GraphState, ResearchTarget


# Node -5
def build_research_targets(state: "GraphState") -> "GraphState":
    """
    Expand approved research plan into independent research targets
    by mapping topics with subtopics and adding relevant queries for
    the mapped pairs.
    """

    plan = state.get("plan")
    canonical_query = state.get("canonical_query", "")

    targets: List[ResearchTarget] = []

    if not plan:
        state["research_targets"] = []
        return cast("GraphState", state)

    topics = plan.get("topics", [])
    subtopics_map = plan.get("subtopics", {})

    for topic in topics:
        for subtopic in subtopics_map.get(topic, []):
            query = f"{canonical_query} {topic} {subtopic}".strip()

            targets.append(
                {
                    "topic": topic,
                    "subtopic": subtopic,
                    "query": query,
                }
            )
            
    return {"research_targets": targets}
