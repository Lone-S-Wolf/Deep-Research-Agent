from typing import List
from langfuse import observe

from graph_v1.states import ResearchArtifact

from graph_v1.infra.tavily import get_tavily_client


# Node-6
@observe(as_type="tool")
def execute_research_unit(target) -> dict:
    """
    Runs once per call via SEND. Uses ResearchTarget as the payload.
    
    Dynamically created multiple times and receives each ResearchTarget
    every time it runs.
    
    Returns ResearchArtifacts only in the format of a list 
    """

    tavily = get_tavily_client()
    if not tavily or not target:
        return {"research_artifacts": []}

    topic = target["topic"]
    subtopic = target["subtopic"]
    query = target["query"]

    artifacts: List[ResearchArtifact] = []

    try:
        results = tavily.search(
            query=query,
            max_results=5,
            search_depth="basic",
            include_answer=False,
            include_raw_content=False,
            freshness=True,
        )

        sources, snippets = [], []

        for item in results.get("results", []):
            if item.get("url"):
                sources.append(item["url"])
            if item.get("content"):
                snippets.append(item["content"].strip())

        if sources or snippets:
            artifacts.append(
                {
                    "topic": topic,
                    "subtopic": subtopic,
                    "query_used": query,
                    "sources": sources,
                    "raw_snippets": snippets,
                    "notes": None,
                }
            )

    except Exception:
        pass

    return {"research_artifacts": artifacts}
