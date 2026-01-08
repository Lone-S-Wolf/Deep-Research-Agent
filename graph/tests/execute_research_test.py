from typing import Dict, List
from unittest.mock import patch

from graph.nodes.execute_research_node import execute_research_unit
from graph.states import ResearchArtifact


# Fake Tavily client
class FakeTavilyClient:
    def search(
        self,
        query: str,
        max_results: int,
        search_depth: str,
        include_answer: bool,
        include_raw_content: bool,
        freshness: bool,
    ) -> Dict:
        return {
            "results": [
                {
                    "url": "https://example.com/page1",
                    "content": "Langfuse is an open-source LLM observability platform.",
                },
                {
                    "url": "https://example.com/page2",
                    "content": "It provides tracing, evaluations, and analytics.",
                },
            ]
        }


# Test
def test_execute_research_unit_success():
    # Input (single ResearchTarget)
    target = {
        "topic": "Open-source LLM observability",
        "subtopic": "Langfuse",
        "query": "Langfuse open-source LLM observability",
    }

    # Patch Tavily client factory
    with patch(
        "graph.nodes.execute_research_node.get_tavily_client",
        return_value=FakeTavilyClient(),
    ):
        result = execute_research_unit(target)

    # -------- Assertions --------
    assert isinstance(result, dict)
    assert "research_artifacts" in result

    artifacts: List[ResearchArtifact] = result["research_artifacts"]
    assert len(artifacts) == 1

    artifact = artifacts[0]

    assert artifact["topic"] == "Open-source LLM observability"
    assert artifact["subtopic"] == "Langfuse"
    assert artifact["query_used"] == "Langfuse open-source LLM observability"

    assert len(artifact["sources"]) == 2
    assert artifact["sources"][0] == "https://example.com/page1"

    assert len(artifact["raw_snippets"]) == 2
    assert "open-source LLM observability platform" in artifact["raw_snippets"][0]

    assert artifact["notes"] is None

    print("test_execute_research_unit_success passed")


if __name__ == "__main__":
    test_execute_research_unit_success()
