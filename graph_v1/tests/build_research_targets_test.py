from graph_v1.nodes.build_research_targets_node import build_research_targets
from graph_v1.states import GraphState

from pprint import pprint


def test_build_research_targets_basic():
    # Minimal input state
    state: GraphState = {
        "canonical_query": "Langfuse open-source LLM observability",
        "plan": {
            "topics": [
                "Open-source LLM observability",
                "LLM tracing",
            ],
            "subtopics": {
                "Open-source LLM observability": [
                    "Langfuse",
                    "open source",
                ],
                "LLM tracing": [
                    "OpenTelemetry",
                ],
            },
            "priorities": {
                "Open-source LLM observability": 1,
                "LLM tracing": 2,
            },
            "rationale": {
                "Open-source LLM observability": "Core platform capability",
                "LLM tracing": "Execution visibility",
            },
        },
    }

    # Execute node
    result = build_research_targets(state)

    # Assertions
    targets = result.get("research_targets")
    assert targets is not None
    assert len(targets) == 3

    expected = [
        {
            "topic": "Open-source LLM observability",
            "subtopic": "Langfuse",
            "query": "Langfuse open-source LLM observability Open-source LLM observability Langfuse",
        },
        {
            "topic": "Open-source LLM observability",
            "subtopic": "open source",
            "query": "Langfuse open-source LLM observability Open-source LLM observability open source",
        },
        {
            "topic": "LLM tracing",
            "subtopic": "OpenTelemetry",
            "query": "Langfuse open-source LLM observability LLM tracing OpenTelemetry",
        },
    ]

    for t, e in zip(targets, expected):
        assert t["topic"] == e["topic"]
        assert t["subtopic"] == e["subtopic"]
        assert t["query"] == e["query"]

    print("\n\n\ntest_build_research_targets_basic passed\n\n\n")
    
    pprint(targets)


if __name__ == "__main__":
    test_build_research_targets_basic()
